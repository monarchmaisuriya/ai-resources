"""Tests for sync-mcp.py. Run: python3 -m unittest scripts/test_sync_mcp.py"""
import importlib.util
import json
import os
import tempfile
import tomllib
import unittest

spec = importlib.util.spec_from_file_location("sync_mcp", os.path.join(os.path.dirname(__file__), "sync-mcp.py"))
sync_mcp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync_mcp)

CLAUDE = {
    "mcpServers": {
        "remote-oauth": {"type": "http", "url": "http://127.0.0.1:9100/mcp", "oauth": {"clientId": "cid", "callbackPort": 3118}},
        "remote-token": {"type": "http", "url": "http://127.0.0.1:9101/mcp", "headers": {"Authorization": "Bearer abc", "CF-Id": "${CF_ID}"}},
        "local-tool": {"type": "stdio", "command": "uv", "args": ["run", "x"], "env": {"LEVEL": "info"}},
        "hyperbox": {"type": "stdio", "command": "hyperbox", "args": []},
    }
}
CODEX = '''model = "gpt"

[projects."/tmp/x"]
trust_level = "trusted"

[mcp_servers.notion]
url = "http://127.0.0.1:9102/mcp"

[mcp_servers.node_repl]
command = "node"

[mcp_servers.node_repl.env]
A = "1"

[mcp_servers.gone]
url = "http://127.0.0.1:9103/mcp"
'''
OPENCODE = {"$schema": "./config.schema.json", "provider": {"p": 1},
            "mcp": {"servers": {"own": {"type": "local", "command": ["own"]}, "gone": {"type": "remote", "url": "http://127.0.0.1:9103/mcp"}}}}


class SyncTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.paths = {k: os.path.join(self.dir, f) for k, f in
                      (("claude", "claude.json"), ("codex", "config.toml"), ("opencode", "opencode.jsonc"), ("state", "state.json"))}
        json.dump(CLAUDE, open(self.paths["claude"], "w"))
        open(self.paths["codex"], "w").write(CODEX)
        json.dump(OPENCODE, open(self.paths["opencode"], "w"), indent=2)
        json.dump({"codex": ["gone"], "opencode": ["gone"]}, open(self.paths["state"], "w"))

    def run_sync(self, *extra):
        return sync_mcp.main(["--claude-config", self.paths["claude"], "--codex-config", self.paths["codex"],
                              "--opencode-config", self.paths["opencode"], "--state", self.paths["state"],
                              "--backup-dir", self.dir, *extra])

    def codex(self):
        return tomllib.load(open(self.paths["codex"], "rb"))

    def opencode(self):
        return json.load(open(self.paths["opencode"]))

    def test_dry_run_writes_nothing(self):
        self.assertEqual(self.run_sync(), 0)
        self.assertEqual(open(self.paths["codex"]).read(), CODEX)

    def test_codex_mirror(self):
        self.assertEqual(self.run_sync("--apply"), 0)
        servers = self.codex()["mcp_servers"]
        self.assertEqual(set(servers), {"remote-oauth", "remote-token", "local-tool", "node_repl"})
        self.assertEqual(servers["remote-oauth"]["oauth"], {"client_id": "cid", "callback_port": 3118})
        self.assertEqual(servers["remote-token"]["http_headers"], {"Authorization": "Bearer abc"})
        self.assertEqual(servers["remote-token"]["env_http_headers"], {"CF-Id": "CF_ID"})
        self.assertEqual(servers["local-tool"], {"command": "uv", "args": ["run", "x"], "env": {"LEVEL": "info"}})

    def test_codex_keeps_everything_else(self):
        self.run_sync("--apply")
        cfg = self.codex()
        self.assertEqual(cfg["model"], "gpt")
        self.assertEqual(cfg["projects"], {"/tmp/x": {"trust_level": "trusted"}})
        self.assertEqual(cfg["mcp_servers"]["node_repl"], {"command": "node", "env": {"A": "1"}})

    def test_opencode_mirror(self):
        self.assertEqual(self.run_sync("--apply"), 0)
        cfg = self.opencode()
        servers = cfg["mcp"]["servers"]
        self.assertEqual(set(servers), {"remote-oauth", "remote-token", "local-tool", "own"})
        self.assertEqual(servers["remote-oauth"], {"type": "remote", "url": "http://127.0.0.1:9100/mcp", "oauth": {"client_id": "cid", "callback_port": 3118}})
        self.assertEqual(servers["remote-token"]["headers"], {"Authorization": "Bearer abc", "CF-Id": "{env:CF_ID}"})
        self.assertIs(servers["remote-token"]["oauth"], False)
        self.assertEqual(servers["local-tool"], {"type": "local", "command": ["uv", "run", "x"], "environment": {"LEVEL": "info"}})
        self.assertEqual(cfg["provider"], {"p": 1})

    def test_second_run_changes_nothing(self):
        self.run_sync("--apply")
        before = (open(self.paths["codex"]).read(), open(self.paths["opencode"]).read())
        self.run_sync("--apply")
        self.assertEqual(before, (open(self.paths["codex"]).read(), open(self.paths["opencode"]).read()))

    def test_backup_kept_and_matches_original(self):
        self.run_sync("--apply")
        backups = sorted(f for f in os.listdir(self.dir) if "-before-mcp-sync-" in f)
        self.assertEqual(len(backups), 2)
        codex_backup = next(f for f in backups if f.startswith("codex-config"))
        self.assertEqual(open(os.path.join(self.dir, codex_backup)).read(), CODEX)

    def test_default_backup_dir_is_not_trash(self):
        default = sync_mcp.build_parser().get_default("backup_dir")
        self.assertNotIn(".Trash", default)
        self.assertTrue(default.endswith(os.path.join("ai-resources", "backups")))

    def test_failed_backup_writes_nothing(self):
        blocker = os.path.join(self.dir, "not-a-dir")
        open(blocker, "w").write("x")
        code = sync_mcp.main(["--claude-config", self.paths["claude"], "--codex-config", self.paths["codex"],
                              "--opencode-config", self.paths["opencode"], "--state", self.paths["state"],
                              "--backup-dir", blocker, "--apply"])
        self.assertEqual(code, 1)
        self.assertEqual(open(self.paths["codex"]).read(), CODEX)
        self.assertEqual(self.opencode(), OPENCODE)

    def test_no_target_written_when_second_backup_fails(self):
        real_copy = sync_mcp.shutil.copy2
        def copy_then_fail_on_opencode(src, dst):
            if "opencode" in os.path.basename(dst):
                raise OSError("disk full")
            return real_copy(src, dst)
        sync_mcp.shutil.copy2 = copy_then_fail_on_opencode
        try:
            self.assertEqual(self.run_sync("--apply"), 1)
        finally:
            sync_mcp.shutil.copy2 = real_copy
        self.assertEqual(open(self.paths["codex"]).read(), CODEX)

    def test_rejects_mixed_variable(self):
        bad = json.loads(json.dumps(CLAUDE))
        bad["mcpServers"]["remote-token"]["headers"]["Authorization"] = "Bearer ${TOKEN}"
        json.dump(bad, open(self.paths["claude"], "w"))
        self.assertEqual(self.run_sync("--apply"), 1)
        self.assertEqual(open(self.paths["codex"]).read(), CODEX)


if __name__ == "__main__":
    unittest.main()

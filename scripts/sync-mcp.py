#!/usr/bin/env python3
"""Mirror the MCP servers configured in Claude Code into Codex and OpenCode.

Source of truth: the user-scope "mcpServers" in ~/.claude.json.
Targets: [mcp_servers.*] tables in ~/.codex/config.toml and mcp.servers in
~/.config/opencode/opencode.jsonc.

Only servers this script manages are written or removed: every server Claude
Code has (minus SKIP), plus names recorded in the state file by earlier runs,
so a server removed from Claude Code is removed from the targets too. Servers
that exist only in a target (for example Codex's node_repl) are never touched.

Dry run by default. --apply backs up each changed file, writes it, and checks
that everything outside the managed servers is unchanged.
"""
import argparse
import json
import os
import re
import shutil
import sys
import time
import tomllib

# Claude Code servers left out of the mirror. hyperbox: its app is not installed.
SKIP = {"hyperbox"}
# Old target names for a server Claude Code knows by another name; removed on sync.
LEGACY_NAMES = {"codex": {"notion"}, "opencode": set()}

WHOLE_VAR = re.compile(r"^\$\{([A-Za-z_][A-Za-z0-9_]*)\}$")
BARE_KEY = re.compile(r"^[A-Za-z0-9_-]+$")
CLAUDE_KEYS = {"type", "url", "headers", "oauth", "command", "args", "env"}


class MirrorError(Exception):
    pass


def kind(name, server):
    unknown = set(server) - CLAUDE_KEYS
    if unknown:
        raise MirrorError(f"{name}: unsupported Claude field(s) {sorted(unknown)}")
    t = server.get("type") or ("stdio" if "command" in server else None)
    if t not in ("http", "stdio"):
        raise MirrorError(f"{name}: expected type http or stdio, got {t!r}")
    return t


def split_vars(name, mapping):
    """Split a header or env map into literal values and values that are one ${VAR}."""
    literal, from_env = {}, {}
    for key, value in (mapping or {}).items():
        m = WHOLE_VAR.match(value)
        if m:
            from_env[key] = m.group(1)
        elif "${" in value:
            raise MirrorError(f"{name}: {key} mixes text and ${{VAR}}; only a whole-value ${{VAR}} is supported")
        else:
            literal[key] = value
    return literal, from_env


def oauth_fields(name, server):
    oauth = server.get("oauth") or {}
    unknown = set(oauth) - {"clientId", "callbackPort"}
    if unknown:
        raise MirrorError(f"{name}: unsupported oauth field(s) {sorted(unknown)}")
    out = {}
    if "clientId" in oauth:
        out["client_id"] = oauth["clientId"]
    if "callbackPort" in oauth:
        out["callback_port"] = oauth["callbackPort"]
    return out


def to_codex(name, server):
    t = kind(name, server)
    entry = {}
    if t == "http":
        entry["url"] = server["url"]
        headers, header_vars = split_vars(name, server.get("headers"))
        if headers:
            entry["http_headers"] = headers
        if header_vars:
            entry["env_http_headers"] = header_vars
        oauth = oauth_fields(name, server)
        if oauth:
            entry["oauth"] = oauth
    else:
        entry["command"] = server["command"]
        if server.get("args"):
            entry["args"] = list(server["args"])
        env, env_vars = split_vars(name, server.get("env"))
        if env_vars:
            raise MirrorError(f"{name}: ${{VAR}} in a stdio env value is not supported")
        if env:
            entry["env"] = env
    return entry


def to_opencode(name, server):
    t = kind(name, server)
    if t == "http":
        entry = {"type": "remote", "url": server["url"]}
        headers, header_vars = split_vars(name, server.get("headers"))
        headers.update({k: "{env:" + v + "}" for k, v in header_vars.items()})
        if headers:
            entry["headers"] = headers
            entry["oauth"] = False
        else:
            oauth = oauth_fields(name, server)
            if oauth:
                entry["oauth"] = oauth
        return entry
    env, env_vars = split_vars(name, server.get("env"))
    env.update({k: "{env:" + v + "}" for k, v in env_vars.items()})
    entry = {"type": "local", "command": [server["command"], *server.get("args", [])]}
    if env:
        entry["environment"] = env
    return entry


# ---- TOML writing (only the shapes to_codex produces) ----

def toml_key(key):
    return key if BARE_KEY.match(key) else json.dumps(key)


def toml_value(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, list):
        return "[" + ", ".join(toml_value(v) for v in value) + "]"
    if isinstance(value, dict):
        return "{ " + ", ".join(f"{toml_key(k)} = {toml_value(v)}" for k, v in value.items()) + " }"
    raise MirrorError(f"cannot write {type(value).__name__} to TOML")


def codex_block(name, entry):
    head = f"mcp_servers.{toml_key(name)}"
    lines = [f"[{head}]"]
    subtables = {k: v for k, v in entry.items() if k in ("oauth", "env")}
    for k, v in entry.items():
        if k not in subtables:
            lines.append(f"{toml_key(k)} = {toml_value(v)}")
    for sub, values in subtables.items():
        lines += ["", f"[{head}.{sub}]"]
        lines += [f"{toml_key(k)} = {toml_value(v)}" for k, v in values.items()]
    return "\n".join(lines) + "\n"


def header_name(line):
    s = line.strip()
    if not s.startswith("["):
        return None
    m = re.match(r'^\[\[?\s*mcp_servers\s*\.\s*("([^"]+)"|[A-Za-z0-9_-]+)', s)
    if not m:
        return ""  # some other table
    return m.group(2) if m.group(2) is not None else m.group(1)


def strip_codex_servers(text, names):
    out, dropping = [], False
    for line in text.splitlines(keepends=True):
        h = header_name(line)
        if h is not None:
            dropping = h in names
        if not dropping:
            out.append(line)
    return "".join(out).rstrip("\n") + "\n"


# ---- sync ----

def plan(current, wanted, managed):
    report = {"add": [], "change": [], "remove": [], "same": []}
    for n in sorted(managed):
        if n in wanted and n not in current:
            report["add"].append(n)
        elif n in wanted and current[n] != wanted[n]:
            report["change"].append(n)
        elif n in wanted:
            report["same"].append(n)
        elif n in current:
            report["remove"].append(n)
    return report


def back_up(path, backup_dir, label, stamp):
    """Copy path into backup_dir and prove the copy is there and complete."""
    backup = os.path.join(backup_dir, f"{label}-before-mcp-sync-{stamp}{os.path.splitext(path)[1]}")
    try:
        os.makedirs(backup_dir, mode=0o700, exist_ok=True)
        shutil.copy2(path, backup)
        if os.path.getsize(backup) != os.path.getsize(path):
            raise OSError(f"backup is {os.path.getsize(backup)} bytes, original is {os.path.getsize(path)}")
    except OSError as e:
        raise MirrorError(f"could not back up {path} to {backup}: {e}; nothing written")
    return backup


def write_atomic(path, text):
    mode = os.stat(path).st_mode & 0o777
    tmp = path + ".mcp-sync-tmp"
    with open(tmp, "w") as f:
        f.write(text)
    os.chmod(tmp, mode)
    os.replace(tmp, path)


def sync_codex(path, servers, previous, apply):
    text = open(path).read()
    old = tomllib.loads(text)
    current = old.get("mcp_servers", {})
    wanted = {n: to_codex(n, s) for n, s in servers.items()}
    managed = set(wanted) | (previous & set(current)) | (LEGACY_NAMES["codex"] & set(current))
    report = plan(current, wanted, managed)
    if apply and (report["add"] or report["change"] or report["remove"]):
        new_text = strip_codex_servers(text, managed)
        new_text += "".join("\n" + codex_block(n, wanted[n]) for n in sorted(wanted))
        new = tomllib.loads(new_text)
        expect = {k: v for k, v in old.items() if k != "mcp_servers"}
        if {k: v for k, v in new.items() if k != "mcp_servers"} != expect:
            raise MirrorError("codex: settings outside mcp_servers would change; nothing written")
        kept = {n: v for n, v in current.items() if n not in managed}
        if new.get("mcp_servers") != {**kept, **wanted}:
            raise MirrorError("codex: written servers do not match the mirror; nothing written")
        report["new_text"] = new_text
    return report, set(wanted)


def sync_opencode(path, servers, previous, apply):
    text = open(path).read()
    try:
        old = json.loads(text)
    except json.JSONDecodeError as e:
        raise MirrorError(f"opencode: {path} is not plain JSON (comments?): {e}")
    current = old.get("mcp", {}).get("servers", {})
    wanted = {n: to_opencode(n, s) for n, s in servers.items()}
    managed = set(wanted) | (previous & set(current)) | (LEGACY_NAMES["opencode"] & set(current))
    report = plan(current, wanted, managed)
    if apply and (report["add"] or report["change"] or report["remove"]):
        new = json.loads(text)
        target = new.setdefault("mcp", {}).setdefault("servers", {})
        for n in managed:
            target.pop(n, None)
        target.update({n: wanted[n] for n in sorted(wanted)})
        report["new_text"] = json.dumps(new, indent=2, ensure_ascii=False) + "\n"
    return report, set(wanted)


def build_parser():
    home = os.path.expanduser("~")
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--apply", action="store_true", help="write the changes (default: dry run)")
    p.add_argument("--claude-config", default=os.path.join(home, ".claude.json"))
    p.add_argument("--codex-config", default=os.path.join(home, ".codex", "config.toml"))
    p.add_argument("--opencode-config", default=os.path.join(home, ".config", "opencode", "opencode.jsonc"))
    p.add_argument("--state", default=os.path.join(home, ".config", "ai-resources", "mcp-mirror.json"))
    p.add_argument("--backup-dir", default=os.path.join(home, ".config", "ai-resources", "backups"))
    return p


def main(argv=None):
    a = build_parser().parse_args(argv)
    paths = {"codex": a.codex_config, "opencode": a.opencode_config}

    claude = json.load(open(a.claude_config)).get("mcpServers", {})
    servers = {n: s for n, s in claude.items() if n not in SKIP}
    state = json.load(open(a.state)) if os.path.exists(a.state) else {}
    try:
        results = {
            "codex": sync_codex(a.codex_config, servers, set(state.get("codex", [])), a.apply),
            "opencode": sync_opencode(a.opencode_config, servers, set(state.get("opencode", [])), a.apply),
        }
        # Every backup is made and checked before any target is written.
        stamp = time.strftime("%Y%m%d-%H%M%S")
        changed = [t for t, (report, _) in results.items() if "new_text" in report]
        for t in changed:
            results[t][0]["backup"] = back_up(paths[t], a.backup_dir, f"{t}-config", stamp)
        for t in changed:
            write_atomic(paths[t], results[t][0].pop("new_text"))
    except MirrorError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    print(f"{'Applied' if a.apply else 'Dry run'}: {len(servers)} servers from Claude Code (skipped: {', '.join(sorted(SKIP & set(claude))) or 'none'})")
    for target, (report, _) in results.items():
        print(f"\n{target}:")
        for k in ("add", "change", "remove"):
            if report[k]:
                print(f"  {k}: {', '.join(report[k])}")
        print(f"  unchanged: {len(report['same'])}")
        if "backup" in report:
            print(f"  backup: {report['backup']}")
    if a.apply:
        os.makedirs(os.path.dirname(a.state), exist_ok=True)
        with open(a.state, "w") as f:
            json.dump({t: sorted(names) for t, (_, names) in results.items()}, f, indent=2)
    else:
        print("\nRun again with --apply to write.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

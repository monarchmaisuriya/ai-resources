"""Verify safeguards against v1.14.0 and the original split against v1.13.0. Run from the repository root."""
from functools import lru_cache
from itertools import product
from pathlib import Path
from hashlib import sha256
import re
import subprocess

ROOT = Path("claude")
SKILL = ROOT / "skills/orchestrator"
REF = SKILL / "references"
CORE = ROOT / "CLAUDE.md"
INDEX = SKILL / "SKILL.md"
MODES = REF / "modes.md"
WRITING = REF / "plain-language.md"
LANES = "answer explain research interrogate plan build diagnose test design review".split()


@lru_cache(None)
def original(file):
    return subprocess.check_output(["git", "show", f"v1.13.0:{file}"])


# Reviewed replacements in v1.14.0 coordinates: first line, old count, new count.
# Pin the replacement bytes so a change within an approved line also fails.
SAFEGUARDS = {
    INDEX: ([(20, 1, 1)],
        "61af7d4b7b5c756baf0f615141a0bd4b7800c5949d014f4d8d85d97c84446e6f"),
    REF / "autonomous.md": ([(159, 1, 1)],
        "f65984e11ce7ab394df9632ae801be4dc1e84afed94fea39bbdd213ebadbc085"),
    REF / "build.md": ([(91, 1, 1), (137, 1, 1), (149, 1, 1)],
        "0ab06812c784e74403c95329dfa07b35776b9e17961bb8274b6f5d1fe17c99f2"),
    REF / "doubles-and-fixtures.md": ([(59, 1, 1), (61, 1, 1), (65, 1, 2)],
        "9bdc80a8cb4459fdfac2c987b0908b9cd91f6b5b17b77702c935f4769c802297"),
    REF / "explain.md": ([(35, 1, 1)],
        "60ed42378ebc0a87480fb4730effcfc18e385e01f58150ed995226bdd1bb97ea"),
    MODES: ([(142, 1, 1)],
        "96996c022d589fcf74be839d0fb18abfaa052100773223b0b1c40514fe84bd22"),
    REF / "protocol/evidence.md": ([(3, 0, 2)],
        "3818809eb9eb162f03758b5b54e9025052638f15b21739de5581f1c853d5af0f"),
    REF / "protocol/git.md": ([(24, 1, 2)],
        "697c0bf73c3fd0beecbc5003b663ee60855113ad664540e3105af28c6c13a17b"),
    REF / "test.md": ([(33, 1, 1)],
        "274819c46808101504b7d26deaa8cf35a10de23661c7ce0e92f1214fb79ca57f"),
}


def check_safeguards():
    restored = {}
    for path, (spans, digest) in SAFEGUARDS.items():
        baseline = subprocess.check_output(["git", "show", f"v1.14.0:{path}"])
        old = baseline.splitlines(keepends=True)
        lines = path.read_bytes().splitlines(keepends=True)
        edits = sha256()
        for first, removed, added in spans:
            start = first - 1
            edits.update(b"".join(lines[start:start + added]))
            lines[start:start + added] = old[start:start + removed]
        if edits.hexdigest() != digest or b"".join(lines) != baseline:
            raise ValueError(f"{path}: unexpected edit relative to v1.14.0")
        restored[path] = baseline
    print("Verified safeguard guides:", len(restored))
    return restored


def check_content(restored):
    # Only these lines changed their routing, location or loading instructions.
    exceptions = {CORE: {132, 234, 316, 386}, INDEX: {29, 30, 48, 74},
                  MODES: set(), WRITING: {3}}
    # Map original one-based ranges to their required destination, in reading order.
    basics = REF / "writing-basics.md"
    destinations = {
        CORE: [(1, CORE), (44, "routing"), (57, CORE), (73, "reply"),
               (91, "evidence"), (128, "style"), (143, "visuals"),
               (179, "flags"), (214, "questions"), (230, CORE),
               (236, "decisions"), (250, "git"), (272, "changes"),
               (285, "security"), (295, "publishing"), (320, CORE),
               (335, "finish"), (350, "reasoning"), (384, "playbooks")],
        MODES: [(1, MODES), (156, REF / "autonomous.md"), (312, MODES)],
        INDEX: [(1, INDEX)],
        WRITING: [(1, basics), (13, WRITING), (80, basics), (140, WRITING),
                  (309, basics), (317, WRITING), (330, basics)],
    }
    expected = {}
    for file, ranges in destinations.items():
        for i, line in enumerate(original(file).decode().splitlines(), 1):
            if i in exceptions[file] or not line.strip() or line == "---":
                continue
            dest = next(d for start, d in reversed(ranges) if start <= i)
            if isinstance(dest, str):
                dest = REF / "protocol" / (dest + ".md")
            expected.setdefault(dest, []).append(line)
    def verify(actual):
        for path, lines in expected.items():
            stream = iter(actual[path].splitlines())
            for line in lines:
                if line not in stream:
                    raise ValueError(f"{path}: missing or reordered {line[:58]}")
    actual = {path: path.read_text() for path in expected}
    actual.update({path: data.decode() for path, data in restored.items() if path in expected})
    verify(actual)
    # Negative control. The removed clause still exists elsewhere in this copy.
    git, reply = REF / "protocol/git.md", REF / "protocol/reply.md"
    clause = next(line for line in expected[git] if "git add ." in line)
    misplaced = {**actual, git: actual[git].replace(clause, ""), reply: actual[reply] + clause}
    try:
        verify(misplaced)
    except ValueError as err:
        assert str(git) in str(err)
    else:
        raise AssertionError("misplaced Git restriction passed")
    print("Ordered lines:", sum(map(len, expected.values())), "destinations:", len(expected))
    print("Reviewed loading edits:", sum(map(len, exceptions.values())), "misplacement rejected")
    prior_files = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", "v1.13.0", "claude"], text=True)
    unchanged = set(map(Path, prior_files.splitlines())) - exceptions.keys()
    for file in unchanged:
        assert restored.get(file, file.read_bytes()) == original(file), file
    print("Other historical files checked:", len(unchanged))


def check_links():
    paths = set()
    for file in ROOT.rglob("*.md"):
        paths.update(re.findall(r"`(references/[\w./-]+\.md)`", file.read_text()))
    for path in paths:
        assert (SKILL / path).is_file(), path
    for link in re.findall(r"\]\(([^)]+)\)", Path("readme.md").read_text()):
        file, _, fragment = link.partition("#")
        assert Path(file).exists(), file
        if fragment:
            headings = re.findall(r"^#+ (.*)$", Path(file).read_text(), re.M)
            assert fragment in [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings], link
    for file in (REF / "protocol").glob("*.md"):
        assert str(file.relative_to(SKILL)) in CORE.read_text(), file
    print("Skill paths:", len(paths))


def check_read_groups():
    # The example commands are also executable documentation. Check their
    # paths and output without passing Markdown to a shell.
    groups = re.findall(r"`cat (references/[^`]+)`", CORE.read_text())
    common, reply = [[SKILL / name for name in group.split()] for group in groups]
    protocol = REF / "protocol"
    assert set(common) == {REF / "writing-basics.md", protocol / "style.md",
                           protocol / "evidence.md", protocol / "publishing.md"}
    assert set(reply) == {protocol / "reply.md", protocol / "reasoning.md"}
    reply.extend(protocol / name for name in ("questions.md", "visuals.md", "flags.md"))
    actions = [protocol / name for name in ("decisions.md", "changes.md", "git.md",
                                           "security.md", "finish.md")]
    paths = common + reply + actions
    assert len(paths) == len(set(paths)), "Duplicate guide in read groups"
    for group in (common, reply, actions):
        size = sum(path.stat().st_size for path in group)
        assert size <= 20_000, (group, size)
    print("Read groups fit the 20 KB budget without duplicate guides")


def workload():
    # Defined scenarios, not telemetry. Answer is a direct factual response.
    # Other lanes include a substantive decision and a question.
    # Excludes optional examples and downstream work common to both versions.
    baseline = {CORE, WRITING}
    current = {CORE, REF / "writing-basics.md"}
    def guides(names):
        return {REF / "protocol" / (n + ".md") for n in names.split()}
    current |= guides("style evidence publishing")
    assert CORE.stat().st_size < 16384
    old = {p: len(original(p)) for p in [CORE, INDEX, MODES, WRITING]}
    totals = []
    for lane, depth, execution in product(LANES, ["minimal","maximal"], ["interactive","autonomous"]):
        assert f"| {lane.title()} |" in CORE.read_text().replace("**", "")
        a, b = baseline.copy(), current.copy()
        if lane != "answer":
            playbook = REF / (lane + ".md")
            assert f"`references/{lane}.md`" in INDEX.read_text()
            old[playbook] = len(original(playbook))
            shared = {INDEX, MODES, playbook}
            if depth == "maximal" and lane in ("plan","research","interrogate"):
                opening = REF / "maximal-opening-step.md"
                shared.add(opening)
                old[opening] = len(original(opening))
            a |= shared
            b |= shared | guides("reply reasoning questions decisions routing visuals")
        if execution == "autonomous":
            a.add(MODES)
            b |= {MODES, REF / "autonomous.md"}
        if lane in ("plan","build","diagnose","test","review"):
            b |= guides("changes git")
        if lane == "build":
            b |= guides("finish")
        before = sum(old[p] for p in a)
        after = sum(p.stat().st_size for p in b)
        assert after < before, (lane, depth, execution, before, after)
        totals.append(100 * (1 - after / before))
        if depth == "minimal" and execution == "interactive":
            print(lane, before, after)
    print("Mode budgets:", len(totals), "reduction range: %.1f to %.1f percent" % (min(totals), max(totals)))


if __name__ == "__main__":
    check_content(check_safeguards())
    check_links()
    check_read_groups()
    workload()

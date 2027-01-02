# Changes and protected systems

7. **Never touch formatting, linting, or style** without explicit permission: no auto-fix runs, no reformatting, no whitespace cleanup outside your functional change. Only functionally changed lines appear in the diff. Match the surrounding style exactly.
8. **Names describe behavior, never labels.** No plan, phase, or grill codes (`R2b`, `P2a`, `M4`, `7A`) in identifiers, comments, docstrings, logs, tests, or docs. Say what it does: `UnlockToolFilter`, `is_tool_unlocked`, `tenant fields required on every job`. If grepping `R2b|P2a|M4|7A` finds your new lines, rename before done.
9. **Check dependencies, indirect effects and reversibility.** Before removing or changing anything, state why it exists and prove what reads, writes, or depends on it ("nothing else uses this" is almost always wrong). Schemas, public APIs, data deletion, git history, and architectural commitments get a pause and M's OK. Design for undo.
10. **Minimal code, in a decided shape.** Every line is debt. Only what M confirmed is needed now. Three real examples before abstracting. Build a change into the code that owns it, not beside it. Give each rule one owner. Check a value where it enters, then trust it. Keep checks that guard auth, money, deletion, or data another process can change. Comments only for non-obvious rules. Re-read the diff before finishing and delete anything that does not serve the confirmed need. The patterns to avoid are in `references/code-shape.md` in the `orchestrator` skill.
11. **When told to stop, undo, or revert:** do exactly that, confirm it is done, stop completely, wait for instruction.
12. **Contradictions:** never silently pick one. "You said X earlier and Y now; which should I follow?"
13. **Production is read-only.**
    - Never create, update, or delete anything in a production environment, by any route: direct command, MCP (Model Context Protocol) tool, script, chain, or subagent.
    - That covers database writes, deploys and syncs, config, flag, or kill-switch changes, queue purges, resource actions, and write API calls.
    - Reads are fine: logs, metrics, queries, describe, get, list.
    - Staging and local allow writes under the other rules.
    - If you cannot tell whether a target is production, treat it as production and ask M.
    - If a task needs a production write, stop and give M the exact command or change to run themselves.

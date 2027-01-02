## 7. Playbooks

All nine playbooks live in one skill, `orchestrator`. Its `SKILL.md` is an index only: it maps each lane to one file, `references/<lane>.md`, and tells the agent to read that whole file before the first action. This file decides the lane; the index only loads the playbook. Three files in `references/` serve every lane: `writing-basics.md` (how every reply to M is written, section 2.3), `visualise.md` (walks and maps, section 2.4), and `handoff.md` (final documentation checks and resuming work, section 5).

The `design` playbook routes to interface design files under `references/design/`: a quality floor, page direction, critique and copy, project design files, native screens, and a set of UX reasoning files.

Shared files have one copy each in `orchestrator/references/`, so nothing needs to be kept in sync. The session mode and execution mode rules are in `references/modes.md`. The ten principles are in `references/ten-principles.md`: start from the need; stands on its own; evidence over confidence; name the tradeoff; count the cost (effort, risk, blast radius); one home for everything; simplest thing that works; fail loudly, undo safely; provably done; kept true.

| Playbook | Contents |
| --- | --- |
| `explain` | lessons on code, a branch, a pull request, a ticket, or a whole project: study, route, one step per reply, optional checks, notes that let a later session continue |
| `research` | quick lookup or time-boxed brief, source hierarchy, evidence grading, research file, independent check, chat briefing; or 6W2H framing (What, Why, Who, When, Where, Which, How, How much), 2 to 4 options with tradeoffs and cost, recommendation |
| `interrogate` | short or full pass; devil's advocate across four risks (value, usability, feasibility, viability), premortem, riskiest assumption, brief file |
| `plan` | light or full plan file (user and outcome, cost and scope, design checklist, decision records, parity table for migrations), independent check, chat briefing, sign-off, after-sign-off rules |
| `build` | write-scope rescan, part by part, tests seen failing first, writing to the ten principles, ship check, done report, offer of a fresh-reader check |
| `diagnose` | stop the damage first, reproduce, trace, hypothesis ledger, diagnosis card, owning layer, structural fix, RCA with owned follow-ups |
| `test` | three modes (cover, audit, verify), test list, level and doubles choice, red before green, manual mutant probe, the `VERIFY:` evidence line, a root-cause method for flaky tests |
| `review` | review of a plan, ADR, research brief, or code change: one rubric per artifact type, the ten principles, a fresh reviewer, author responses, rounds up to the session mode's limit, review brief; security audit mode |
| `design` | interface design: which file to read for which task (quality floor, new pages, critique and audit, interface copy, native screens, UX reasoning, states, accessibility, patterns to refuse) |

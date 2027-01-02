---
name: orchestrator
description: >-
  Route M's software work to the relevant playbook. Use for coding lessons,
  onboarding, project tours, challenging assumptions or decisions, handoffs,
  resuming work, feature priorities, go-to-market strategy, adoption and pilot analysis, domain
  modeling, terminology, market and user research, competitor profiles, UI and logic prototypes, user flow
  audits, drop-off, nudges, progress feedback and personalized recommendations.
  Plan features or refactors, implement approved plans, diagnose failures or
  slow code, write and audit tests, draft BDD scenarios and acceptance criteria,
  review changes, removals or decisions, audit security, design or critique
  interfaces, write competitor comparisons, sales copy and product benefits, rewrite dense text,
  draft persuasive proposals and stakeholder messages, and rehearse difficult conversations.
  Map code and dependencies for “show my code”. Walk through “what happens when”
  or “simulate”. Compare structure or behaviour across PRs, branches or commits.
---

# Orchestrator

Before the first external read, load the opening rule in `references/protocol/evidence.md` if it is not already in context. This applies even to direct answers and standalone use. If unavailable, stop before reading outside material.

## How to use it

Reuse every complete read from the current context, including those made before opening this index. Use the core’s separate read groups. Only request missing paths. Read only uncovered sections after truncation. Reload changed files and follow the compaction rules below.

1. Use the lane M's core rules already chose, and use the table below only to find its file. If M named a playbook, use that one. Only when no lane was chosen, pick from the table, and ask M if two fit or none fits, except Research versus Plan and Answer versus Explain, which core section 1 decides without asking.
2. Read the whole playbook file before the first action. Never read part of it, never work from memory of it, and read it again after the conversation has been summarized.
3. Read the other files a playbook names when it tells you to, at the path it gives: in full, unless the playbook names a section.
4. Every path in a playbook is relative to this folder (the folder that holds this file). When a playbook hands a file to a subagent, turn the path into an absolute one, and tell the subagent the absolute path of this folder as the base for every `references/` path it will meet.
5. Before the first playbook of a session, read `references/modes.md` in full and settle the session mode and the execution mode as it says. In autonomous execution mode, its rules 8 to 15 decide when a playbook's "wait for M" applies. A subagent skips this rule.
6. When a playbook says "core section" followed by a number, it means that section of M's core rules (`CLAUDE.md` in Claude Code, `AGENTS.md` in Codex: the same file, which the agent tool loads every session). If that file is not in your context, say so in your reply, and draw any diagram as ASCII in a code fence. Read the matching numbered entry in the global file and follow its required detail before acting. If a required file is missing, stop and report it.
7. Shared files support the chosen lane. For a handoff, session wrap-up or resumption of interrupted work, read the relevant section of `references/handoff.md`. A summary alone stays in Answer. A request for a walk or a map ("show my code", "visualise", "simulate", "step through", "map", "what does this PR change or touch") reads `references/visualise.md` and stays in the Answer lane unless it needs another. `references/writing-basics.md` is read before the first substantive reply of every session, because it shapes how every reply to M is written (a subagent reads it too; its reader is the agent that called it); for writing examples, documents, rewrites or checks read the matching sections of `references/plain-language.md`. For sales language, use its “Sales copy and product benefits” section.

## Playbooks

| Playbook | Use it when | File |
| --- | --- | --- |
| Explain | M wants to understand a topic that takes several ideas in order | `references/explain.md` |
| Interrogate | M wants an idea, feature, or proposal challenged | `references/interrogate.md` |
| Research | M needs a sourced answer, or 2 to 4 options compared | `references/research.md` |
| Plan | Work needs a written design and M's sign-off before it starts | `references/plan.md` |
| Build | M has signed off a plan and it is time to implement | `references/build.md` |
| Diagnose | Something is broken, wrong, slow, or confusing | `references/diagnose.md` |
| Test | Tests are to be written, audited, or run | `references/test.md` |
| Review | A plan, research brief, decision record, or code change needs judging, or a codebase needs a security audit | `references/review.md` |
| Design | M wants interface design work (a direction, a critique, an audit, a flow, interface copy), or another playbook's work touches a user interface | `references/design.md` |

## Files the playbooks use

Do not read these up front, except `references/modes.md`, which rule 5 reads first, and `references/writing-basics.md`, which rule 7 reads before the first substantive reply. Also load the global protocol’s triggered sections. Autonomous work requires `references/autonomous.md` before action.

| File | Used by |
| --- | --- |
| `references/handoff.md` | final documentation checks, handoffs and resuming interrupted tasks |
| `references/modes.md` | all lanes: session mode and execution mode (settled by rule 5) |
| `references/maximal-opening-step.md` | research, interrogate, plan (maximal session mode only; named by rule 6 of `references/modes.md`) |
| `references/ten-principles.md` | every playbook except design and explain |
| `references/misuse-patterns.md` | plan, build, diagnose, review |
| `references/code-shape.md` | plan, build, diagnose, test, review |
| `references/domain-modeling.md` | resolving project terminology and testing the meaning of contracts |
| `references/prototype.md` | design comparisons and exploratory trials in research, plan and build |
| `references/product-decisions.md` | interrogate, research, plan and review when feature priority, launch strategy, adoption or pilot results drive a decision |
| `references/rubric-plan.md` | plan, review |
| `references/rubric-adr.md` | plan, review |
| `references/rubric-research.md` | research, review |
| `references/rubric-code.md` | review |
| `references/adr-template.md` | plan |
| `references/design-checklist.md` | plan, review |
| `references/acceptance-examples.md` | BDD scenarios, disputed rules and executable acceptance examples |
| `references/test-quality.md` | test |
| `references/doubles-and-fixtures.md` | test |
| `references/frameworks.md` | test |
| `references/flaky-tests.md` | test |
| `references/full-audit.md` | review |
| `references/security-audit.md` | review (security audit mode), `references/rubric-code.md` |
| `references/writing-basics.md` | all lanes and subagents before the first substantive reply and after compaction |
| `references/plain-language.md` | examples by reply part, writing for other readers, text checks and rewrites |
| `references/visualise.md` | every lane: walks and maps of code (core section 2.4); it names the files in `references/visualise/` |
| `references/design/craft.md` | design, build, review, and every HTML visual for M (core section 2.4) |
| `references/design/ADAPTATIONS.md` | design; read before any file under `references/design/intent/` |
| `references/design/` (every other file) | named by `references/design.md` |

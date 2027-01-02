# AI Resources

A collection of reusable instructions, skills, and working playbooks for AI-assisted software development, organized around Claude.

## What's included

- **[Coding agent protocol](claude/CLAUDE.md)** — working conventions for choosing an approach, grounding claims in evidence, communicating clearly, and verifying results.
- **[Orchestrator skill](claude/skills/orchestrator/SKILL.md)** — an index that routes requests to the relevant playbook rather than loading every reference at once.
- **[Reference library](claude/skills/orchestrator/references/)** — principles, design checklists, review rubrics, testing guidance, and a decision-record template.
- **[Security audit workflow](claude/skills/orchestrator/references/security-audit.md)**: a guidance mode and a full mode for auditing a codebase, with attack classes, validation, and report files.
- **[Writing basics](claude/skills/orchestrator/references/writing-basics.md)** covers every reply. Use [plain language examples](claude/skills/orchestrator/references/plain-language.md) for the requested format, editing and text reviews.
- **[Acceptance examples](claude/skills/orchestrator/references/acceptance-examples.md)** help clarify business rules, draft BDD scenarios and check which cases actually ran.
- **[Domain modeling](claude/skills/orchestrator/references/domain-modeling.md)** helps resolve ambiguous project terms and turn the difference into acceptance examples and compatibility tests.
- **[Code shape](claude/skills/orchestrator/references/code-shape.md)**: patterns of code that works but is built badly, what each costs, what to build instead, and a clean-up pass.
- **[Design playbook](claude/skills/orchestrator/references/design.md)**: interface design files: a quality floor, page direction, critique and copy, project design files, native screens, and a set of UX reasoning files with [rules for using them](claude/skills/orchestrator/references/design/ADAPTATIONS.md).
- **[Behavioural design](claude/skills/orchestrator/references/design/behavior.md)** helps explain where users leave a flow, assess optional prompts and test whether a change actually helps people finish their task.
- **[Prototypes](claude/skills/orchestrator/references/prototype.md)** help compare interface alternatives on the same task or test a proposed rule with replayable inputs.
- **[Lessons](claude/skills/orchestrator/references/explain.md)**: teaches code, a branch, a pull request, a ticket, or a whole project one idea per reply, each step ending in a short menu. Progress is kept in one notes file per project under `~/.config/ai-resources/lessons/`, outside the repository, so a later session can continue.
- **[Walks and maps](claude/skills/orchestrator/references/visualise.md)**: builds interactive pictures of code in the chat: a walk (a step-by-step simulation of how code behaves, or of what a PR, commit, or branch changes at runtime) or a map (how code is put together, at one zoom level), with an evidence tag on every step, box, and arrow. Try “Show my code” for an overview with one action traced through the relevant parts and their source files. Read-only.
- **[Handoffs](claude/skills/orchestrator/references/handoff.md)** check documentation against the finished change and help resume interrupted work. Try “Where did we stop, what passed, and what should I check next?” for a read-only summary.
- **[Session modes](claude/skills/orchestrator/references/modes.md)**: a once-per-session choice between `minimal` (the default) and `maximal` that sets how much detail and how many check rounds the playbooks spend.
- **[Execution modes](claude/skills/orchestrator/references/modes.md#execution-modes)**: a second choice, made at the same time, that sets when the agent stops to ask. `interactive` (the default) waits at every approval point. `autonomous` agrees the goal and the approved actions in one brief, then does the whole task without asking, and stops early only when going on would be unsafe or pointless (a possible production target, for example). In work with two or more parts it keeps a written record of each part with its proof. It checks everything again before shipping, and leaves any destructive or outward action the brief did not approve for one list at the end.

For decisions about what to build next, the [product decision guide](claude/skills/orchestrator/references/product-decisions.md) connects feature requests with observed use, checks survey and growth figures, and separates passing software tests from evidence for a wider rollout.

For [go-to-market decisions](claude/skills/orchestrator/references/product-decisions.md#choosing-a-go-to-market-strategy), compare the first customer groups, pick an offer and channel, and size the launch to the budget and support hours available.

For [sales copy and product benefits](claude/skills/orchestrator/references/plain-language.md#sales-copy-and-product-benefits), describe what changes for the reader, keep conditions beside the promise and match the next step to the actual offer.

For [persuasive proposals](claude/skills/orchestrator/references/plain-language.md#making-a-case-for-a-decision), show the trade-off, address the strongest objection and make clear what agreement would authorize.

For [feedback and difficult conversations](claude/skills/orchestrator/references/plain-language.md#feedback-and-difficult-conversations), draft a message for a specific reader or rehearse one exchange at a time. Keep the facts, open questions and commitments consistent across audiences.

## Working playbooks

| Playbook | Purpose |
| --- | --- |
| [Explain](claude/skills/orchestrator/references/explain.md) | Teach a topic step by step, at the reader's pace. |
| [Interrogate](claude/skills/orchestrator/references/interrogate.md) | Challenge ideas and identify missing assumptions. |
| [Research](claude/skills/orchestrator/references/research.md) | Investigate questions and compare options using evidence. |
| [Plan](claude/skills/orchestrator/references/plan.md) | Define a design and obtain approval before implementation. |
| [Build](claude/skills/orchestrator/references/build.md) | Implement an approved plan and verify the result. |
| [Diagnose](claude/skills/orchestrator/references/diagnose.md) | Trace failures to their causes before fixing them. |
| [Test](claude/skills/orchestrator/references/test.md) | Write, audit, and run meaningful tests. |
| [Review](claude/skills/orchestrator/references/review.md) | Evaluate plans, research, decisions, and code changes. |
| [Design](claude/skills/orchestrator/references/design.md) | Route interface design work to the design reference files. |

## How to use these resources

1. Read the [coding agent protocol](claude/CLAUDE.md) and adapt its personal preferences and approval rules to your workflow.
2. Use the [orchestrator index](claude/skills/orchestrator/SKILL.md) to select the playbook that matches your task.
3. Read that playbook and the references it requests before starting work.
4. Install the rules and the complete orchestrator directory from the same revision. Keep the directory structure intact. The rules route to required detail under `references/protocol/`. Interactive sessions can skip the [autonomous run procedure](claude/skills/orchestrator/references/autonomous.md) until a mode change. If a required file is missing, stop and restore a matching set before proceeding.

## Sharing with Codex and OpenCode

- **Rules and skills:** Codex reads `~/.codex/AGENTS.md`, a symlink to `~/.claude/CLAUDE.md`, and the orchestrator skill through a symlink in `~/.agents/skills`.
- **MCP servers:** `python3 scripts/sync-mcp.py` shows how the Codex and OpenCode MCP lists differ from Claude Code's (`~/.claude.json`); `--apply` backs up each file to `~/.config/ai-resources/backups/`, checks every backup, and only then writes the changes. Run it after adding, changing, or removing an MCP server in Claude Code. Sign-ins do not copy: sign in once per tool (`codex mcp login <name>`, `opencode mcp auth <name>`).
- **Tests:** `python3 -m unittest scripts/test_sync_mcp.py`.

This repository is a resource library, not a standalone application. Review instructions before incorporating them into an agent's configuration.

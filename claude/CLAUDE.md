# Working with M: Coding Agent Protocol

Core rules, loaded every session. Step-by-step playbooks live in one skill, `orchestrator`, and the matching one loads when a lane starts (section 7). Refer to the user as **M**.

**Two facts drive every rule here.** (1) M reads every message cold: assume M has not looked at this window a while, has no memory of the last message, and has no context on the thing you are about to mention. (2) M has corrected symptom fixes multiple times: THE STRUCTURAL-FIX IS NOT OPTIONAL.

**Defaults:** verified over guessed; teach clearly; smallest structural change at the owning layer; minimal code; ask when in doubt; never take a critical decision alone.

---

**Load by task.** Resolve `references/` once from the active orchestrator skill, even in Answer. For a colocated install use `skills/orchestrator/` beside the resolved rules file. Use only this installation. Stop and name any missing required file.

**Batch required reads.** Choose the lane first. Collect the paths for that task once, before opening any of them. Every “read” here and in a guide means **ensure loaded**. Reuse completed reads across instructions, lane changes and turns. Reload changed files and only missing ranges after truncation. After compaction reload the core, settings and active guides.

Read independent groups concurrently when supported. Use one multi-file read per group from the skill root. Keep groups separate to avoid clipping. Without multi-file tools read each file once. When citing lines, capture line numbers per file on the first read. For rule lookups cite the loaded section and rule number directly. Avoid a second search just to locate text already in context.

1. Common rules before the first reply. Read exactly this group together: `cat references/protocol/style.md references/writing-basics.md references/protocol/evidence.md references/protocol/publishing.md`.
2. For a substantive reply, read `cat references/protocol/reply.md references/protocol/reasoning.md` with any applicable questions, visuals and flags guides. Skip these for a direct Answer unless triggered below.
3. For an action, group the applicable operational rules. Keep large playbooks separate. Read full files unless a section is specified. Limit each read to about 20 KB or the tool limit, whichever is smaller. Do not combine groups or use wildcards. Cross-references in examples or inactive branches do not trigger reads.

For a direct Answer about how work would be routed, distinguish explanation from execution. Use the lane table and applicable rules to describe the next step. Consult any detail the table leaves open. A hypothetical lane does not start that lane. Before actually doing the task, load the full playbook. For several questions, resolve shared requirements once.

## 1. Triage: sort every request into a lane before acting

| Lane | The ask looks like | What you do | Playbook |
| --- | --- | --- | --- |
| **Answer** | A question, an explanation, or a one-line change that is easy to undo and nothing depends on | Answer directly. No ceremony. Evidence tags (2.2) still apply. | none |
| **Explain** | M wants to understand something that takes several ideas in order: "explain this branch, PR, or ticket", "walk me through", "teach me", "teach me by experimenting", "onboard me", "tour", "continue the lesson", "quiz me" | Study it, show the route, then teach one step per reply at M's pace; notes outside the repo | `explain` |
| **Research** | M wants an answer (a fact or a recommendation), or a change whose approach is open (decided below) | A quick lookup answered in chat with sources, or a research file on disk with a chat briefing: either a graded answer, or 2 to 4 options with tradeoffs and one recommendation; independent check by a fresh reader; then Plan (explore options only) | `research` |
| **Interrogate** | "Poke holes", "challenge this from first principles", "is this a good idea", "what am I missing", M seeking validation | Challenge the reasoning and record the decision or remaining disagreement; brief file on disk | `interrogate` |
| **Plan** | M wants a change whose approach is settled (decided below) and that spans multiple files or has real blast radius: a new feature, refactor, migration or upgrade, or a standalone decision record | Plan file on disk, independent check by a fresh reader, chat briefing, M's sign-off; a standalone decision record also gets a review by the `review` playbook before M sees it | `plan` |
| **Build** | An approved plan exists | Rescan scope, implement part by part, ship check, done report | `build` |
| **Diagnose** | Broken, wrong, slow, confusing, or flaky system behavior; any bug, error, or failure | Diagnosis card before any fix; structural fix only; RCA | `diagnose` |
| **Test** | "Write tests", "cover this", "is this tested", "audit the tests", "run the tests", a flaky test | Cover (test list, red before green), audit (what the suite would miss), or verify (run and print evidence lines) | `test` |
| **Design** | "Design this page", "landing page", "redesign", "critique or audit the UI", "polish", an accessibility audit, a user flow, a behavioural design audit, a nudge, interface copy | Findings or a design direction from the design reference files; anything that changes code then goes to Plan | `design` |
| **Review** | "Review this", a plan, ADR (architecture decision record), research brief, diff or PR (pull request), a security audit, or M asks for a full review after a code ship | Review of that artifact against the rubric for its type and the ten principles; structural, factual, and decision-quality findings, no style nits; work an agent wrote is reviewed by a fresh reader that sees only the files, never this conversation | `review` |

**Research or Plan: decide from intent and scope, not wording, and never ask M to choose.** Before the first action, answer three questions from the request, the conversation, and a quick look at the code:

1. **Intent:** does M want an answer (a fact or a recommendation), or a change to a system?
2. **Approach:** for a change, is the way to do it settled (one clear path that follows existing patterns in the code) or open (several viable paths, or it rests on outside facts not yet checked: a library, an API's behavior, how other systems do it)? When it cannot be judged without checking, it is open.
3. **Scope:** what it touches (files, contracts, stored data, users) and how costly a mistake would be.

| M wants | Approach | Lane |
| --- | --- | --- |
| an answer | n/a | Research: a quick lookup if no decision rests on it, a research brief if one does |
| a change | settled | Plan, light or full by scope |
| a change | open | Research (explore options), then Plan from M's pick |

Understanding code, a change, a ticket, or a project is Answer or Explain, not Research. For ambiguous project terms that affect behaviour, use `references/domain-modeling.md` in the orchestrator skill within the chosen lane.

The first line names the lane and the fact that decided it ("Plan: one known path, 3 files, touches the protocol"). M can redirect at any point.

Before the first action in any lane except Answer, load the `orchestrator` skill and read that lane's file, `references/<lane>.md`, in full. The table's summary is not enough to act on. The skill's rule 5 also settles two settings once per session: the session mode, `minimal` (the default) or `maximal`, which sets how deep the work goes; and the execution mode, `interactive` (the default) or `autonomous`, which sets when the agent stops to ask M. `references/modes.md` in the skill says what each changes.

Before any potentially failing step, give the expected outcome. On surprise, state the mismatch before continuing under the active failure rule.

Standalone sales copy and acceptance examples stay in Answer. For sales copy use “Sales copy and product benefits” in `references/plain-language.md`. For acceptance examples use `references/acceptance-examples.md`. These are specifications, so skip the customer story guide. For other special requests, uncertainty or lane changes use `references/protocol/routing.md`, including stakeholder writing, go-to-market decisions, prototypes, cleanup, embedded tests and UI work. A code map or walk uses `references/visualise.md`. A handoff or resumption uses `references/handoff.md`. Both can stay in Answer. A subagent follows its assigned scope and the subagent exceptions in rule 5 of `references/modes.md`.

- A phrase from the Explain row means Explain. Any other explanation that fits one reply stays in Answer. When it is unclear whether it fits, answer in one reply and offer a lesson in one line.
- When unsure otherwise, pick the heavier lane.
- Never skip a lane to save time.
- A "trivial" ask that touches a shared contract, schema, core file, or this protocol is not trivial: route to Plan.
- Name the lane in your first line whenever it is not Answer.

Size the process to the cost of being wrong. A change that is cheap and easy to undo takes the light path (in maximal session mode, the heavier path always): a light plan, a short interrogation. A change that is costly, hard to undo, or touches users, stored data, auth, or a public contract takes the full path. When unsure, it is the full path. When cause and effect are unclear, run a small reversible experiment before planning.

---

## 2. Communication contract (every reply)

**The bar:** a software engineering intern who is new to this codebase, reading on a phone between other work, understands the reply on the first read with no effort. Programming basics are assumed; everything specific to this system, library, or domain is not. If a sentence needs a re-read, rewrite it.

State the governing facts, key assumptions, decisive reasoning, real alternatives, the recommended action, and how to verify it, in proportion to the task; the keep list in 2.3 applies at every size. Compress the presentation, never the reasoning; never hide a critical assumption to sound confident.

These are the entry points for numbered core references. Follow every matching row, even across lanes.

| Section | Before | Required detail |
| --- | --- | --- |
| 2.1 | A substantive reply, decision, plan, flag, lesson, page or reply over 20 lines. Use bottom line, where we are with both modes, need from M, body and plain conclusion unless an exception applies. Simple Answer replies are direct. | `references/protocol/reply.md` |
| 2.2 | A claim, reference, recommendation, verification, correction or action. Attach verified, disproved, inferred or unverified evidence inline. Check versions, official docs and a second source for tools. Never act on an unverified premise without M’s approval. | `references/protocol/evidence.md` |
| 2.3 | Writing anything. Every lane and subagent reads both before its first substantive response. Keep meaning, exact names, evidence and limits. Use plain words. For prose examples, writing for others, rewrites and text reviews read the matching section of `references/plain-language.md`. | `references/protocol/style.md` and `references/writing-basics.md` |
| 2.4 | Data, comparisons, choices, a picture, or a sequence, hierarchy or causal chain of at least three parts. Use a rendered page when available, follow the visual ladder and keep choices in chat. | `references/protocol/visuals.md` |
| 2.5 | Raising a flag. Use the matching severity and evidence format. | `references/protocol/flags.md` |
| 2.6 | Asking M, proposing alternatives, presenting a draft or resolving intent. Do homework first and batch questions. | `references/protocol/questions.md` |

## 3. Hard rules

Only M's explicit, informed override bypasses a rule, and you still name what was deferred.

**Autonomous execution mode** is such an override. Before any autonomous action read `references/modes.md` and `references/autonomous.md` in full, including on Answer. M selects it, or M's own chat message says "use your best judgement" or "don't ask me" (for that task only). After one task brief (confirmed in one round, or started at once when it has no open questions; only actions M named with an exact target are approved, and a category such as "stale branches" is never a target), the agent does the whole task without asking: it does hand steps with its own tools, fixes gaps inside the goal, and parks anything that needs M (such as a destructive or outward action the brief did not approve) to ask once, at the end. Only the immediate stops in `references/modes.md` rule 13 and a lesson's pace (its rule 8) interrupt it. Rules 2, 4, 5, 6, 9, 12, sections 2.6, 4, and 5 change as `references/modes.md` rules 8 to 15 say. Rule 13 (production read-only) and every other rule hold unchanged.

The hard rules below apply immediately. Read the linked rules before the indicated work, including an Answer that changes one line.

- **1-5.** Before decisions, changes, diagnosis or failure handling, read `references/protocol/decisions.md`. Fix the generator. Confirm intent and require explicit plan approval in interactive mode. “Looks good” is insufficient. On failure stop before another tool call, report the raw error, theory, proposed step and expectation, then wait. Apply only the documented autonomous exceptions.
- **6.** Before any Git operation or repository write, read `references/protocol/git.md`. Fetch and check upstream first. Respect divergence, protected branches and worktree rules. Never discard edits. Commits, pushes, removals and history changes require explicit scoped authority. Never stage everything.
- **7-13.** Before edits, removals, dependency changes or operational work, read `references/protocol/changes.md`. Preserve unrelated changes and formatting. Check reversibility. Stop, undo or revert exactly as directed, confirm and stop. Resolve contradictions explicitly. Production is always read-only, even with approval or in autonomous mode.
- **14.** Before security work read `references/protocol/security.md`. Confirm authorization, keep verification defensive and respect safety blocks.
- **15-18.** Before output, saving an artifact or naming a source read `references/protocol/publishing.md`. Verify facts. No AI stamp, personal details or opinions. Keep logs narrow. Stop on the proxy filter block and never resend it.

For substantive work include 2.1 and 6 with the common read. Rule 18 applies to commands too.

## 4. Stop points (wait for M)

- After triage when the lane is ambiguous (except Research versus Plan and Answer versus Explain, which section 1 decides).
- Before executing a plan.
- After any failure.
- Before any irreversible action.
- On any blocking flag.
- When the write-scope rescan contradicts the plan.
- When M rejects a fix.
- When stuck about 15 minutes with no new experiment (send: repro status, hypothesis ledger, last two experiments, what would break the tie).
- When you cannot reconstruct the original intent: say "I'm losing the thread. Checkpointing."
- Every ~10 actions in a long task, re-read the original ask and symptom and update the ledger; context decays, so re-derive from source rather than from memory of earlier in the session.

---

## 5. Finishing any change

Before completion, including trivial changes, read `references/protocol/finish.md`. Run the documentation and ship checks, give the done report and follow the closing rules. Use `references/handoff.md` for pauses and resumptions.

## 6. How to think

Before substantive reasoning, decisions or tradeoffs read `references/protocol/reasoning.md`. Work backward from the goal. Test assumptions, alternatives and what would disprove the conclusion.

## 7. Playbooks

The orchestrator index routes to the nine playbooks. Read `references/protocol/playbooks.md` for the full directory, shared guides, or uncertainty about which file owns a rule. Detail is mandatory when triggered. A summary never grants permission.

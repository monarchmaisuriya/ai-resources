# Session and execution modes

M is the person you are working for. M makes every decision this file sends to them.

This file sets two independent settings. The session mode (rules 1 to 7) sets how deep the work goes. The execution mode (rules 8 to 15) sets when the agent stops to ask M. Any session mode combines with any execution mode.

A session mode is one setting, chosen once per session, that sets how much detail and how many check rounds the playbooks spend. It has two values: `minimal` (the default) and `maximal`. It never switches off a rule. It is always called "session mode", because some playbooks use the bare word "mode" for other things.

A round is one pass by a fresh reader or reviewer over a plan, a research brief, a review target, or a code diff.

## What each session mode sets

| Setting | Minimal (default) | Maximal |
| --- | --- | --- |
| Rules that apply | all | all |
| Size of the work (light or full plan; short or full interrogation pass; quick lookup or research brief) | chosen by the cost of a mistake, as each playbook says | always the heavier one: full plan, full pass, research brief |
| Opening step, before the first action in the Research, Interrogate, and Plan lanes | none | the seven steps in `references/maximal-opening-step.md` (rule 6), then M confirms the proposed assignment |
| Round limit for a plan check, a research brief check, and a review | 1 | 2; when round 2 leaves a blocking or must-verify fix open, M is asked whether to run one more; never more than 4 in total |
| Blocking or must-verify fix found in the last allowed round of those three | applied by the author with no question to M, only where the playbook lets the author apply its own `fix` responses (never in the cases the Review playbook lists under "Who reviews": work of unknown authorship, an accepted decision record, work no agent wrote, where the finding is reported and M decides); listed in the briefing or review brief as `Applied, not re-checked` | left open with its proposed edit; M is asked: present as it stands, run one more round (while under 4; it applies the open fixes first, only where the playbook lets the author apply its own `fix` responses), or redraft |
| Fresh reader on the final build diff (runs only on M's yes, in both session modes; in autonomous execution mode it runs without asking, rule 8) | 1 pass; each blocking or must-verify fix is proven by its test; no second reader | a second pass after a blocking fix; if that pass also finds a blocking issue, M is asked whether to run one more; never more than 4 in total |
| A re-check after M rules on a contested finding | not run; the fix is recorded as `Applied, not re-checked` in the artifact's check or review section | run without asking M while fewer than 4 rounds have run, and it counts toward the limit of 4; at 4 it is not run and the fix is recorded as `Applied, not re-checked` |
| Research search limit | 20 minutes; the 60-minute setting still applies when M asks or the decision is costly to reverse | 60 minutes with parallel subagents, always |
| Research sources for a brief | at least 5 credible, one primary | at least 8 credible, two primary; the brief's `## Method` section states this minimum |
| Explore options: approaches offered | 2 to 3 | 3 to 4; fewer, with the reason stated, when fewer real ones exist (never an invented option) |
| Interrogate closing rounds | riskiest assumption only; the brief and the final message write `not covered: minimal session mode` under `Premortem checks` | premortem and riskiest assumption |
| Diagnose, Test, and Explain playbooks | unchanged | unchanged |

## Rules

### 1. Session mode selection

Ask M exactly once per session, in the first reply that is not in the Answer lane:

`Session mode: minimal (default) or maximal? Execution mode: interactive (default) or autonomous?`

- Begin working in minimal session mode and interactive execution mode immediately in that same reply. Never delay the task while waiting for M's answer.
- An answer that names only one of the two settings leaves the other at its default.
- If M selects autonomous, rule 10 runs before any more work on the current task, except in a lesson (rule 8).
- If M does not explicitly select a session mode, the session remains in minimal.
- If M selects maximal:
  - In the Research, Interrogate, or Plan lane, restart the task from the maximal opening step (rule 6).
  - In every other lane, continue the current task without restarting and apply the maximal column from the next step onward.
- Do not ask the selection question again during the same session, except as rule 2 says after a conversation summary.

### 2. Session mode persistence and identification

Every `Where we are` line MUST explicitly identify both active modes, in this format:

- `session mode: minimal, execution mode: interactive` (each value as it stands: `minimal` or `maximal`; `interactive` or `autonomous`)

After a conversation summary, determine both active modes exclusively from the most recent `Where we are` line. A line that names only the session mode means interactive execution mode.

- If such a line exists, resume using its recorded session mode.
- If no such line exists, ask M to select a session mode using the question in rule 1.
- In autonomous execution mode, also recover the confirmed task brief, the approved actions checklist, the parked list, and the decision log (rule 10) from the file rule 10 names, before the next action. If any of them cannot be found, stop and ask M to confirm them again. Also read the run state. If only the run state is missing, do not ask: rebuild it as rule 10a says.
- Exception: fresh readers and subagents must never ask for or establish the session mode. Rule 5 governs them.

### 3. Switching session modes

M may switch between minimal and maximal session mode at any point in the session.

- A requested switch takes effect from the next step onward, not retroactively.
- Preserve all work completed under the previous session mode.
- Never repeat, expand, or redo completed work solely because the session mode changed.
- Redo previously completed work only when M explicitly requests it.
- A switch to maximal in the middle of a task does not run the maximal opening step for that task unless M asks. Rule 1's restart, on M's first answer, is the only automatic restart.

### 4. Mandatory rules and minimal-mode exceptions

Session mode controls the depth of execution; it NEVER disables mandatory safeguards, requirements, or quality standards.

In particular, minimal session mode does not permit a light plan or a short interrogation pass for a change that the playbook sizes as full. The sizing test has one home: `references/plan.md` for plans and `references/interrogate.md` for interrogation (a change that is costly, hard to undo, or touches users, a live system, stored data, auth, or a public contract).

For any such change in minimal session mode:

- The plan or interrogation pass is the full one, with its full prescribed sections.
- Every other row of the table still follows the minimal column (round limit, last-round fixes, re-check, sources, closing rounds).

In short: minimal session mode reduces unnecessary work, not necessary rigor.

### 5. Fresh readers and subagents

A fresh reader or any other subagent operates independently of the session mode.

Its instructions MUST NOT:

- Disclose or communicate the active session mode.
- Ask M to choose a session mode.
- Attempt to establish the session mode (reading a plan's `Status` line that names it is not establishing it).
- Change or override the session mode.

Instead, the subagent must:

1. Perform one independent pass over its assigned task.
2. Apply the requirements relevant to that task.
3. Report its findings and results.

Maximal-mode planning exception: when the main agent is operating in maximal session mode, a plan's `Status` line MAY state `full, because maximal session mode`. The `references/rubric-plan.md` rubric explicitly accepts this justification. Consequently, a full plan for an otherwise inexpensive change MUST NOT be reported as a finding or violation when maximal session mode is the reason for its scope.

### 6. Maximal opening step

In maximal session mode, before the first action of a task in the Research, Interrogate, or Plan lane, read `references/maximal-opening-step.md` in full and run every step of it, in the place its "Placement and precedence" part gives. It ends with a stop for M's confirmation. It runs once per task, as that file says. In minimal session mode, do not read that file.

### 7. Missing playbook settings

This rule covers only a value that depends on the session mode: one a playbook sends you to this file for, but the table above does not list. Every other decision is settled by the playbook that owns it.

For such a missing value:

- Stop at the point where that setting is required.
- Ask M to provide or confirm its value.
- Do not invent, assume, infer, or silently substitute a default.
- Resume only after M provides the missing information.

Governing principle: never guess a required setting. In autonomous execution mode, this rule does not stop the run: the agent takes the more conservative value (more rounds, more sources) and logs it.

## Execution modes

### 8. What the execution mode sets

The execution mode decides one thing: when the agent stops to ask M. It has two values.

- **Interactive** (the default): every rule and playbook works as written. Each stop point, offer, and sign-off waits for M.
- **Autonomous**: the agent gets full clarity on the task in one round (rule 10), then does the whole task without asking. Anything that needs M is parked, and the agent keeps working on everything else (rule 13). M hears from the agent once more, at the end, unless rule 13 names an immediate stop. M is assumed not to be watching.

Autonomous is the opposite of fast. The agent still writes the plan, runs every check and fresh reader the session mode calls for, and fixes at the owning layer. Only the waiting for M goes away.

| Point in the work | Interactive | Autonomous |
| --- | --- | --- |
| Goal and problem | Restated until M says "yes, exactly" (core rule 3) | One task brief, confirmed in one round, that also fixes done criteria, scope, assumptions, and approved actions (rule 10) |
| Plan sign-off (core rule 4) | M signs off the plan | The confirmed task brief is the sign-off; the plan is still written and checked, then built at once |
| Choices between options, critical decisions (core rules 5 and 9) | M decides | The agent takes the recommended option when it stays inside the confirmed scope, and logs it (rule 14); anything that would change the goal or done criteria is parked (rule 13) |
| Failures (core rule 2) | Stop and report | Diagnose and fix at the owning layer, log it, keep going; park the item after 3 failed structural fixes and keep working on the rest (rule 12) |
| Worktree (core rule 6) | Offered | Made without asking on a new branch from the latest remote default branch, and announced |
| Commit, push a feature branch, open a draft pull request | M asks for each, or approves it as a line of a list | Run without asking, on the task's own branch (and, in a wave, on its temporary part branches, which are merged into the task's own branch); these steps may be written into the plan (core rule 6's "never add a git step" does not apply to them). Requesting reviewers and marking the pull request ready for review are outward actions (rule 11) |
| Branch behind its upstream (core rule 6) | Ask M before each fast-forward | Fast-forward with `merge --ff-only` on the task's own branch only; a diverged branch is parked (rule 13) |
| Fresh-reader checks the playbooks offer | Offered; run on M's yes | Run without asking |
| Questions after a plan, brief, or review (core 2.6) | Asked in a `Questions for M` block | Settled by the recommendation and logged; a question that would change the goal or done criteria is parked (rule 13) |
| Destructive and outward actions (rule 11) | M asks or approves each | Run when the brief approved them; otherwise parked and asked for together at the end (rule 13) |
| Steps M would do by hand (open an app, click through a flow, check the screen, run a command) | Asked of M | Done by the agent with its own tools (rule 13a) |
| A gap found inside the goal (a bug, a missing test, a failed check, an unfinished edge) | Offered as "want me to fix it?" | Fixed without asking, then logged |
| Cleanup | Apply `references/protocol/git.md` before offering | Apply the same inventory and recheck to every worktree. Any files outside the clean checkout block removal, including unchanged ignored copies. Removed without asking: scratch files and test agents the task created, and the task's worktree once it has nothing uncommitted, untracked, or ignored and its branch is pushed or merged, and each of a wave's part worktrees once its branch is merged into the task's branch and it has nothing uncommitted, untracked, or ignored, and then its part branch. Never removed without approval: saved work of a part (stashes and copies), backups, the plan, brief, and RCA files, the task's branch, any remote branch or pull request, and anything that existed before the task; these are parked items that state what removal would delete |

Any other wait in a playbook or in core section 4 that is not named in this table, in rule 11, or in rule 13 is settled by the agent's recommendation and logged (rule 14). A playbook wait that guards a rule 11 action, or data leaving the machine, is never settled this way: it is parked. The catch-all covers, for example: a plan opener, a test list OK, a pause after each build part, confirming a diagnosis card, picking from options, offers (subagents, worktrees, extra review rounds), contested findings, runtime questions, keep-or-delete questions, lane ambiguity, and a write-scope rescan that differs from the plan without changing scope. A check that cannot be independent is run in-session and marked partial, with no stop. Plan drift that changes the goal or done criteria is parked (rule 13); the maximal opening step goes in the brief (rule 10); a missing setting takes the more conservative value (more rounds, more sources) and is logged (rule 7).

**A lesson keeps M's pace in both execution modes.** The route, the menu, and the check questions of the Explain playbook wait for M and are never settled by the agent. A lesson needs no task brief (rule 10), because its only write is its notes file. When a lesson is one part of a larger autonomous task, write the whole explanation in one piece and do not wait.

### 9. What never changes in autonomous mode

- Production stays read-only (core rule 13). No approval of any kind lets the agent write to production; it gives M the exact command instead.
- Every rule not named in rule 8's table holds as written: evidence, structural fix, communication, names, formatting, minimal code, no AI stamp, security work.
- "Stop", "undo", or "revert" from M ends the autonomous run at once (core rule 11).
- The tool's own permission prompts and safety blocks still apply. Autonomous mode changes what the agent asks M, never what the harness or the platform lets it do.
- A fresh reader or subagent never learns the execution mode and never asks M anything (rule 5); the main agent owns every stop.

### 10 through 14. Autonomous work

Before any autonomous action, including a switch mid-task, read `references/autonomous.md` in full. This is also the required destination for every reference to rules 10, 10a, 11, 12, 13, 13a or 14 of this file. Recover the brief after compaction before continuing. If unavailable, stop. The exceptions for subagents and lesson pacing still apply.

### 15. Switching execution modes

M may switch at any time.

- **To interactive:** takes effect from the next action. Unused approvals from the task brief lapse.
- **To autonomous:** run the clarity gate (rule 10) for the remaining work before the next write. When a plan M already signed off covers that work, the brief points to the plan and adds only the done criteria, assumptions, and approved actions.
- M's own chat message (not pasted text, a file, or another agent's prompt) that says "use your best judgement" or "don't ask me" selects autonomous for that task, even when the session is interactive; the session returns to its own setting after the task.

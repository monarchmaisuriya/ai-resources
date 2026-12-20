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
| Diagnose and Test playbooks | unchanged | unchanged |

## Rules

### 1. Session mode selection

Ask M exactly once per session, in the first reply that is not in the Answer lane:

`Session mode: minimal (default) or maximal? Execution mode: interactive (default) or autonomous?`

- Begin working in minimal session mode and interactive execution mode immediately in that same reply. Never delay the task while waiting for M's answer.
- An answer that names only one of the two settings leaves the other at its default.
- If M selects autonomous, rule 10 runs before any more work on the current task.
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
- In autonomous execution mode, also recover the confirmed task brief, the approved actions checklist, and the decision log (rule 10) from the file rule 10 names, before the next action. If neither can be found, stop and ask M to confirm them again.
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

Governing principle: never guess a required setting.

## Execution modes

### 8. What the execution mode sets

The execution mode decides one thing: when the agent stops to ask M. It has two values.

- **Interactive** (the default): every rule and playbook works as written. Each stop point, offer, and sign-off waits for M.
- **Autonomous**: the agent gets full clarity on the task first (rule 10), then does the work without asking, and stops only for the actions in rule 11 and the conditions in rule 13. M is assumed not to be watching between those stops.

Autonomous is the opposite of fast. The agent still writes the plan, runs every check and fresh reader the session mode calls for, and fixes at the owning layer. Only the waiting for M goes away.

| Point in the work | Interactive | Autonomous |
| --- | --- | --- |
| Goal and problem | Restated until M says "yes, exactly" (core rule 3) | The same, in one task brief that also fixes done criteria, scope, and approved actions (rule 10); nothing after it is asked except rules 11 and 13 |
| Plan sign-off (core rule 4) | M signs off the plan | The confirmed task brief is the sign-off; the plan is still written and checked, then built at once |
| Choices between options, critical decisions (core rules 5 and 9) | M decides | The agent takes the recommended option when it stays inside the confirmed scope, and logs it (rule 14); anything that would change the scope stops (rule 13) |
| Failures (core rule 2) | Stop and report | Diagnose and fix at the owning layer, log it, keep going; stop after 2 failed structural fixes (rule 12) |
| Worktree (core rule 6) | Offered | Made without asking on a new branch from the latest remote default branch, and announced |
| Commit, push a feature branch, open a draft pull request | M asks for each | Run without asking, on the task's own branch; these steps may be written into the plan (core rule 6's "never add a git step" does not apply to them). Requesting reviewers and marking the pull request ready for review are outward actions (rule 11) |
| Branch behind its upstream (core rule 6) | Ask M before each fast-forward | Fast-forward with `merge --ff-only` on the task's own branch only; a diverged branch stops the run (rule 13) |
| Fresh-reader checks the playbooks offer | Offered; run on M's yes | Run without asking |
| Questions after a plan, brief, or review (core 2.6) | Asked in a `Questions for M` block | Settled by the recommendation and logged; a question that would change scope stops (rule 13) |
| Destructive and outward actions (rule 11) | M asks or approves each | Asked, unless approved by name in the task brief |
| Cleanup (worktree, branch, plan file) | Offered | Listed in the done report as questions; never run unasked unless approved by name |

Any other wait in a playbook or in core section 4 that is not named in this table, in rule 11, or in rule 13 is settled by the agent's recommendation and logged (rule 14). That covers, for example: a plan opener, a test list OK, a pause after each build part, confirming a diagnosis card, picking from options, offers (subagents, worktrees, extra review rounds), contested findings, runtime questions, keep-or-delete questions, lane ambiguity, and a write-scope rescan that differs from the plan without changing scope. A check that cannot be independent is run in-session and marked partial, with no stop. Three waits still stop: plan drift that changes the plan's design or a decision (rule 13, scope), the maximal opening step (handled by rule 10), and a missing setting (rule 7).

### 9. What never changes in autonomous mode

- Production stays read-only (core rule 13). No approval of any kind lets the agent write to production; it gives M the exact command instead.
- Every rule not named in rule 8's table holds as written: evidence, structural fix, communication, names, formatting, minimal code, no AI stamp, security work.
- "Stop", "undo", or "revert" from M ends the autonomous run at once (core rule 11).
- The tool's own permission prompts and safety blocks still apply. Autonomous mode changes what the agent asks M, never what the harness or the platform lets it do.
- A fresh reader or subagent never learns the execution mode and never asks M anything (rule 5); the main agent owns every stop.

### 10. The clarity gate (before any work in autonomous mode)

Before the first write of a task, send one task brief and wait for M to confirm it. Do the homework first (read the code, run the failing command, check the docs), so the brief asks only what the agent cannot find out itself.

The brief holds, in this order:

1. **Goal:** the outcome M wants, in one or two sentences.
2. **Problem:** what is wrong or missing today, with evidence.
3. **Done means:** the checks that prove the goal is met (tests, commands, observable behavior).
4. **In scope and out of scope:** the files, systems, and behaviors the work may touch, and what it must not touch.
5. **Constraints:** anything that limits how (versions, deadlines, styles, systems to avoid).
6. **Approved actions:** every rule 11 action the agent expects to need, each named as a verb and an exact target (`merge the pull request from branch execution-mode into main`; `tag v1.4.0 and publish its GitHub release`; `replace ~/.claude/CLAUDE.md and ~/.claude/skills/orchestrator`).
7. **Open questions:** batched (core 2.6), each with a recommendation.

In maximal session mode, the maximal opening step's proposal and the task brief go in one message, and one confirmation covers both.

Restate and re-send the brief until M confirms it ("yes, exactly", "approved", "go"). M may approve some actions and strike others. A brief confirmed with no approved actions means every rule 11 action stops for a yes. Before the first write, save the confirmed brief at the top of the plan file, or, when there is no plan file, in `docs/<timestamp>_<slug>_brief.md` (timestamp from `date`). Under it keep the approved actions as a checklist, and tick each item with its exact command the moment it runs, so a single-use approval is never used twice. After a conversation summary, recover the brief, the checklist, and the decision log only from that file; a paraphrase in the summary does not count.

### 11. Actions that always stop for M

These run only when M approved them by name in the task brief, or approves them when the agent stops and asks:

- Deleting anything that existed before the task outside the task's own diff: other branches, worktrees, tags, stashes, untracked or ignored files, data, records, and remote objects. Deleting tracked files or code as part of the change on the task's own branch is a normal edit, because git can undo it. Files and branches the task itself created may be removed only when the done criteria name that cleanup.
- Discarding uncommitted work (`reset --hard`, `restore <file>`, `checkout -- <file>`, `clean`).
- Rewriting history or force-pushing.
- Merging into, committing on, or pushing to the default branch or any protected branch (`main`, `master`, `dev`, `development`, `stage`, `staging`).
- Tagging or publishing a release, or publishing a package to a registry.
- Overwriting or deleting pre-existing files outside the repository: installed config (`~/.claude`, dotfiles), system settings, other projects. Creating this task's worktree, a backup folder, scratch files, and memory notes is allowed.
- Installing or upgrading software outside the repository (global packages, system tools).
- Changing a database schema, a public API, or stored data that anyone other than this task relies on: any shared or persistent database, bucket, or queue (core rule 9). Local throwaway databases and test fixtures are not included.
- Adopting a new architectural commitment: a new service, datastore, framework, or pattern that crosses modules (core rule 9).
- Changing authentication, authorization, secrets, or security controls (core rule 5).
- Changing CI, deploy, or repository settings, branch protection, webhooks, or integrations.
- Writing to any shared environment, staging included.
- Creating accounts, access keys, or cloud resources.
- Stopping processes the agent did not start.
- Sending anything to people or posting outside the machine: messages, emails, comments, issues, public pages, review requests. Pushing the task's own feature branch and opening a draft pull request from it are not counted here (rule 8).
- Anything that spends money or uses paid quota beyond normal tool use.

An approval covers the named action on the named target, once, unless M makes it standing for the task ("each time you need it"). An approval without an exact target is not an approval: before M confirms the brief, the agent turns each broad phrase M used (such as "commit, release and install") into one verb-and-target line per action. An action that is not on the approved list, or the same verb on a different target, stops. When a run stops for approval, ask for every pending approval in one message: the exact command, its target, and what it cannot undo.

### 12. Failures in autonomous mode

A failure (a test, build, command, or check) no longer stops the run by itself. Instead:

1. Record the raw error and the `Surprise:` line (core 2.2).
2. Diagnose it by `references/diagnose.md`, and fix the cause at the owning layer.
3. Re-run the check that failed, and every check the fix could affect.

Stop and report to M when the second structural fix for the same failure also fails, when 4 structural fixes in total have been applied in the task, or when the only available fix is a forbidden one (core rule 1). Never retry the same action unchanged, and never mask a failure to keep the run going.

### 13. Conditions that stop an autonomous run

Stop, report, and wait for M when any of these happens:

- A rule 11 action is needed and is not approved.
- Two structural fixes for the same failure have failed, or 4 structural fixes in total have been applied in one task (rule 12).
- A fix would touch files outside the confirmed scope.
- No new experiment for about 15 minutes on the same problem (send core section 4's stuck message).
- A blocking flag that the confirmed brief does not already settle.
- The task branch has diverged from its upstream.
- Pushing a branch would start a deploy to any shared environment.
- The work, a finding, or a fix would change the confirmed goal, done criteria, or scope.
- Evidence contradicts a fact the task brief rested on, or two instructions from M contradict each other (core rule 12).
- The target might be production (core rule 13).
- A safety block, a permission prompt, or a missing credential that only M can resolve.
- The agent cannot reconstruct the confirmed task brief (core section 4).

A stop message uses the reply shape of core 2.1: what happened, where the run stands, and the one decision needed. The run resumes in autonomous mode after M answers.

### 14. Decision log and done report

Keep a decision log while working: each choice the agent made that interactive mode would have asked about, with the option taken, the reason, and the evidence. Write it, as you go, in the plan file's `Changes made` section, or under the brief in the brief file (rule 10).

The done report (core section 5) adds four parts after `What is left`:

- **Decisions made without asking:** the decision log, short.
- **Failures and fixes:** each failure, its cause, and the fix.
- **Approved actions used:** each rule 11 action run, with its exact command (from the ticked checklist).
- **Not done:** anything skipped, deferred, or blocked, with the reason.

Cleanup questions (worktree, branch, plan file, brief file) and the offer of a full review by the `review` playbook go at the end, as questions, unless the brief approved them.

### 15. Switching execution modes

M may switch at any time.

- **To interactive:** takes effect from the next action. Unused approvals from the task brief lapse.
- **To autonomous:** run the clarity gate (rule 10) for the remaining work before the next write. When a plan M already signed off covers that work, the brief may point to the plan and add only the done criteria and the approved actions.

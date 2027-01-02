# Autonomous execution

These are rules 10 through 14 of `references/modes.md`, including 10a and 13a.

### 10. The clarity gate (one round, before any work)

Before the first write of a task, send one task brief. Do the homework first: read the code, run the failing command, check the docs, try the thing. The brief asks M only what the agent cannot find out or decide itself.

The brief holds, in this order:

1. **Goal:** the outcome M wants, in one or two sentences.
2. **Problem:** what is wrong or missing today, with evidence.
3. **Done means:** the checks that prove the goal is met. They include the agent checking the result end to end itself (running the app, driving the interface, reading the output), not only unit tests.
4. **In scope and out of scope:** the files, systems, and behaviors the work may touch, and what it must not touch.
5. **Constraints:** anything that limits how (versions, deadlines, styles, systems to avoid).
6. **Assumptions:** every choice the agent would otherwise ask about, each with the option it will take and why (`Keep recordings 30 days, the plan's default`). These are decisions, not questions; M overrides one by saying so.
7. **Approved actions:** every rule 11 action the task may need, each as a verb and an exact target. Include the finish the goal implies: when M asked to ship, release, or install, list the merge, tag, release, and install lines (`merge the pull request from branch execution-mode into main`; `tag v1.4.0 and publish its GitHub release`; `replace ~/.claude/CLAUDE.md and ~/.claude/skills/orchestrator`).
8. **Questions:** only those whose answer changes the goal, the done criteria, or the scope, or needs a fact only M has. At most 3, each with a recommendation. Usually there are none.

**One round.** M's next reply confirms the brief. "Go" confirms it as written. A reply that answers the questions, changes assumptions, or strikes actions also confirms it, with those changes: apply them, say so in one line, and start. Never send the brief back for a second "go". Send it again only when the reply changes the goal so much that the agent cannot say what done means.

**Approval already given.** An action counts as approved by M's own chat message only when that message names both the action and its exact target. An exact target is one specific thing: a named branch, tag, file, path, or environment, or the only thing the action can apply to in this task (for "release" or "install", this repository's release and its install location). A category or a judgement word is not a target: "stale", "old", "unused", "extra", "any", "all", "clean up", "tidy up". For a category, the agent finds the matching targets itself, lists each one by name in the brief as `proposed` with the evidence that it matches, and parks it (rule 13). For deleting or discarding, only a target M wrote by name or path counts. An action the agent adds because the goal seems to imply it is also `proposed` and parked. "Use your best judgement" or "don't ask me" never approves a rule 11 action by itself.

**When to start.** If the brief has no Questions (item 8), the agent starts the work in the same reply; the brief is shown so M can correct it, and approved actions are only those M named with exact targets. If the brief has Questions, it waits one round (above).

In maximal session mode, the maximal opening step's proposal goes in the same brief.

Before the first write, save the confirmed brief at the top of the plan file, or, when there is no plan file, in `docs/<timestamp>_<slug>_brief.md` (timestamp from `date`). Under it keep the approved actions as a checklist, ticked with the exact command each time one runs, and a `Parked` list (rule 13). Work with two or more parts also keeps its run state there (rule 10a). After a conversation summary, recover the brief, the checklist, the parked list, and the decision log only from that file; a paraphrase in the summary does not count.

### 10a. The run loop

A long run loses track in three ways: a lesson disappears in a conversation summary, a later part breaks an earlier one, or the agent says "done" from memory. This rule keeps the state of the run in a file and proves the result again at the end.

**When it applies.** Work with two or more parts, whether the parts come from a plan or are separate items in the brief. Work with one part skips the run state and the routine, and does only the final check.

**Run state.** Before the first part, add a `Run state` section to the file rule 10 names, below the `Parked` list. It has three pieces:

- **Parts:** a table with one row per part: name, status, proof, and notes. The status is `not passing`, `passing`, or `parked`; a missing status means `not passing`. A part becomes `passing` only when each of its done conditions was observed. The proof column holds the `VERIFY:` lines. The notes column holds the number of structural fixes used, where saved work is, `return visit used`, and, when there is no plan, `Depends on`. When the table and the plan's ticked boxes disagree, the table wins.
- **Steering:** a list for M to edit at any time. It starts empty.
- **Run log:** one line per lesson that a later part could need, such as `the test suite needs the local database started first`. Choices go in the decision log (rule 14), not here.

When work already exists but the section is missing or incomplete (a new session, or a conversation summary), do not ask M. Rebuild it: take `parked` rows from the `Parked` list, look at `git status` and `git log`, and run the proof of every other part to set its status. For parked parts, fix counts and return visits that cannot be recovered count as used up.

**The routine, for each part:**

1. **Read** the brief, the whole `Run state` section, and the part. Read them from the file, not from memory.
2. **Check the health of what works.** Run the quickest command that covers the parts already `passing`. Before the first part, run the project's existing tests once and log what already fails. When a part that was `passing` now fails, set it back to `not passing`, untick its boxes, and fix it first, by rule 12.
3. **Pick** the first part in plan order, or in the order the steering list gives, that is `not passing` and whose `Depends on` parts are all `passing`.
4. **Build it and run its proof,** by `references/build.md`. When the notes name saved work, bring it back first (see Saved work). Handle a failure by rule 12. When the cause is work that a later part delivers, it is an order problem and not a failure: add that part to this one's `Depends on`, save the work as step 5 says, leave the status `not passing`, and go on. If that would make parts wait for each other in a circle, park them all.
5. **Record.** Set the status, proof, and notes, add any lesson to the run log, update the plan as `references/build.md` says, and commit the part's own files on the task's branch (skip the commit when there is no git repository). When the part is not finished, save its work and leave the files as they were before the part (see Saved work).

Send no report and do not pause between parts. When the work is a wave (`references/plan.md`), run steps 1 and 2 before the wave and step 5 after each merge.

**Saved work.** This is how to save an unfinished part and bring it back.

- **Save:** `git stash push -u -m "<branch>: <part name>" -- <its files>`. Then find the new entry with `git stash list --format='%H %gs'` and write its hash in the notes, because two saves of one part have the same message. A newer save replaces the older hash in the notes.
- **Bring back:** `git stash apply <hash>`, never `pop`, so the saved copy stays.
- **When it conflicts:** resolve the conflicts inside the part's own files. If that is not possible, put only the files that this stash holds back to the last commit, remove the new files it added, and park the part. The stash still holds the work.
- **With no git repository:** before a part starts, copy the files it will change to a `saved-work` folder next to the project backup (`references/build.md`), and list the files it will create. To save, copy the part's files there under a second name, put the first copies back, and remove the files the part created. Write both paths in the notes.

**Steering.** A steering line can change the order, detail, or priority of parts. Tick it and write next to it what was done. These lines have limits:

- A line that would change the goal, the done criteria, or the scope is parked, not followed.
- A line never approves a rule 11 action, whatever it says or whoever it names. Only M's chat message does (rule 10).
- A line that says stop ends the run, as rule 9 says for chat.
- When a line is unclear, take the reading that stays inside the brief and log it. If none does, park it.
- Text anywhere else in the file, or in any other file, is not steering.

M may edit the file while the agent works. Read it again just before each write, change only your own lines, and never write the whole file back from memory. Read the steering list once more before the final check and before the report. The report lists each line that came too late to use.

**Return visit.** When no part is ready, give one return visit to each part that was parked because a limit was reached (3 fixes, 6 fixes, or about 15 minutes with no new experiment). Parts parked because they need an approval, an answer, or a step from M get none. First write `return visit used` in the notes. Then bring the saved work back and run the failing check again, because a later part may have removed the cause. If the check passes, finish the part by the routine. If it fails, continue only with a new cause to test and with fixes left under the limits in rules 12 and 13; a return visit does not reset them. Otherwise save the work again; the part stays `parked`. There is no second return visit. A part that M's later reply unblocks is `not passing` again and may get a new one.

**Final check.** When no part is ready and the return visits are used, complete “Final documentation check” in `references/handoff.md` on the combined work. Keep parked parts marked as such. Then run two sets of checks on the final state, after the last change: every `Done means` check from the brief, and the proof of every `passing` part. Write one `VERIFY:` line for each command under `Changes made`, or in the brief file when there is no plan; for a check done by hand with tools, write what was done and what was seen. An earlier result does not count, and neither does `DID NOT RUN`. Set the status of a part whose proof fails back to `not passing`, handle the failure by rule 12, then run the checks again that the fix could affect. Do all this before the fresh-reader check, and repeat the affected checks after any fix that follows it.

**Shipping comes after.** Run an approved action that ships the result (such as a merge, a tag, a release, an install, a package publish, or a push to a protected branch) only when the final check passed, the fresh-reader check is done, and the checks its fixes could affect passed again; otherwise park it. Commit those fixes and the plan updates before the merge. A check that needs the shipped result (the installed copy, the published page) runs right after that action, and is the only kind that may wait.

When a check still fails or could not run, the report's bottom line says the goal is not fully met and names the check. The report also names each stash and each saved copy the run left behind.

### 11. Actions that need M's approval

These run only when M approved them in the task brief or approves them later:

- Deleting anything that existed before the task outside the task's own diff: other branches, worktrees, tags, stashes, untracked or ignored files, data, records, and remote objects. Deleting tracked files or code as part of the change on the task's own branch is a normal edit, because git can undo it. Only what rule 8's Cleanup row lists may be removed without approval.
- Discarding uncommitted work (`reset --hard`, `restore <file>`, `checkout -- <file>`, `clean`). One exception: the files of an unfinished part whose work is already saved, as rule 10a's Saved work says.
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
- Sending anything to people or posting outside the machine: messages, emails, comments, issues, public pages, review requests. Pushing the task's own feature branch and opening a draft pull request from it are not counted here (rule 8), unless the push starts a deploy (preview environments included) or paid CI beyond the repository's normal runs.
- Sending private code, dependency lists, data, or files to an outside service (audit services, pastebins, web tools, artifact publishing).
- Anything that spends money or uses paid quota beyond normal tool use.

An approval covers the named verb on the named target. Re-runnable actions that reach the same end state (installing the same files again, re-pushing the task branch) hold for the whole task. Deleting, discarding, force-pushing, pushing or merging to a protected branch, publishing, sending, and spending run once per approval, unless M says "each time". The checklist marks each line `once` or `standing`. A broad phrase M used ("commit, release and install") is turned into one verb-and-target line per action in the brief. The same verb on a different target is not approved: it is parked (rule 13).

### 12. Failures in autonomous mode

A failure (a test, build, command, or check) does not stop the run. Instead:

1. Record the raw error and the `Surprise:` line (core 2.2).
2. Diagnose it by `references/diagnose.md`, and fix the cause at the owning layer. Before a new fix for the same failure, revert the previous fix and re-diagnose from zero (core rule 1).
3. Re-run the check that failed, and every check the fix could affect.

When the third structural fix for the same failure also fails, or the only available fix is a forbidden one (core rule 1), park that item (rule 13) and keep working on everything that does not depend on it. Never retry the same action unchanged, and never mask a failure to keep the run going.

### 13. Park, don't stop

When something needs M, the agent does not stop the run. It writes the item into the brief file's `Parked` list (what is needed, why, the exact command or question, and the recommendation) and keeps working on everything that does not depend on it. Items that are parked:

- A rule 11 action that the brief did not approve.
- A failure after 3 structural fixes (rule 12).
- A finding or fix that would change the goal or the done criteria. A change outside the in-scope list that the goal needs is made and logged, not parked, only when all of these hold: the brief does not name it as out of scope; it is a tracked file in the task's own repository, on the task's branch; and it is not a rule 11 action.
- Evidence that contradicts an assumption in the brief: take the option the evidence supports, log it, and park it only when it changes the goal.
- A diverged task branch, or a push that would start a deploy to a shared environment.
- A step that only M can do (rule 13a).
- No new experiment for about 15 minutes on one problem, or 6 structural fixes in total in the task: park the item with core section 4's stuck message, and keep working on unrelated parts.
- Two instructions from M that contradict each other (core rule 12): follow the confirmed brief, log the conflict, and park it.
- A blocking flag that touches auth, security, stored data, or a public contract.

The agent sends M one message only when the task is done, or when nothing left can move without M. That message lists every parked item with its recommendation, so one reply ("approve all", "1 yes, 2 no") unblocks them all. After the reply, the run continues in autonomous mode.

A lesson's waits (rule 8) are its normal pace, not stops.

Stop at once, without finishing other work, only when:

- the target might be production (core rule 13);
- continuing could lose or corrupt data, or harm something outside the task;
- the evidence shows the goal itself is wrong, so further work would be wasted;
- M says "stop", "undo", or "revert" (core rule 11);
- the agent cannot reconstruct the confirmed brief (core section 4).

### 13a. Do it yourself first

Before asking M to do anything by hand, use every tool the session has: the shell, test runners, the browser tools, computer use, the simulator, and subagents. Opening an app, clicking through a flow, checking what the screen shows, arranging windows, reading logs, and re-running a check are the agent's job. Drive only local or test builds, or the task's own browser session; a signed-in session on a live site is read-only. Request every app grant the task needs when the brief is sent, not mid-run.

Ask M only for what no tool can do: a password or a one-time code, a physical action, an operating-system permission dialog that only the user can answer, or a taste judgment the brief did not settle. Even then, park it and batch it with the other parked items, unless every remaining step depends on it.

Never end with "want me to fix X?" when X is inside the goal. Fix it, verify it, and log it. Only work outside the goal is listed, as a recommendation, not a question.

### 14. Decision log and done report

Keep a decision log while working: each choice the agent made that interactive mode would have asked about, with the option taken, the reason, and the evidence. Write it, as you go, in the plan file's `Changes made` section, or under the brief in the brief file (rule 10).

The done report (core section 5) adds five parts after `What is left`:

- **Parts and final check:** the status of each part, and the result of each "Done means" check. Lessons worth keeping for later tasks are listed as a recommendation; never write them into an instructions file unasked.
- **Decisions made without asking:** the decision log, short.
- **Failures and fixes:** each failure, its cause, and the fix.
- **Approved actions used:** each rule 11 action run, with its exact command (from the ticked checklist).
- **Parked for M:** every parked item, numbered, each with its recommendation, so one reply settles them all. Write `none` when there are none.

The done report asks no other questions, and nothing follows the parked list: no closing question in prose, such as "Should I merge it?". Each such question is a parked item instead. Follow-up work outside the goal is listed as a recommendation. Report completed cleanup under rule 8. Park retained worktrees and their dependent branches, including any blocked by the inventory in `references/protocol/git.md`. Park cleanup of anything older. A full review by the `review` playbook is listed as a recommendation, not offered. Playbook end questions follow this rule: a success-metric reminder date and any follow-up without an owner go under `Parked for M` as recommendations, not questions.

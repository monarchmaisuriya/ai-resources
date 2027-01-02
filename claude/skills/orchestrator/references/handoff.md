# Finishing work and handing it over

Use the section that fits the request. Keep the current lane, execution mode and approval rules. A request for a summary or handoff alone is read-only. Give it in chat unless M requested a file or the active playbook already maintains one. A question about what comes next does not end the task.

## Final documentation check

Run once on the combined change before final sign-off. Keep per-part checks in place. If a later fix changes the result, revisit the affected records and checks. For a read-only task, report gaps without editing.

1. **Establish the scope.** Compare the original goal and later corrections with the actual work. In git, use the known starting commit, task commits, staged and unstaged diffs, and new files. A clean working tree can hide a whole session of committed work. Keep unrelated edits separate, including edits in shared files. If the starting point is unknown, use confirmed paths and diffs and state the coverage gap.
2. **Follow the change to its readers.** Use the table below only for affected records. Read the latest version before editing. Update the source of the guidance and link to it from other places. Preserve accepted decisions and historical entries. Follow the repository's process for superseding a decision or regenerating derived files.
3. **Check in both directions.** For each changed claim, locate the implementation or verification that supports it. For each renamed or removed item, search for its old name and check inbound links, anchors, examples and indexes. Keep intentional historical references and supported aliases. Verify new destinations from the reader's starting point.
4. **Reconcile open work.** Compare each affected task or open question with its completion condition. Close it only with proof and authority to edit the record. Leave items awaiting final tests open until the normal status update after those tests. If a dependency or intended consumer disappeared, flag the item for reconsideration. Keep blocked, deferred and unverified work distinct from completed work.

| Change | Check where someone will rely on it |
| --- | --- |
| User-visible behaviour, command or default | Getting-started steps, help text, sample configuration and recovery instructions |
| Contract or architectural decision | Consumer examples, migration guidance, architecture overview and decision status |
| Skill or playbook | Discovery description, routing table, referenced sections and worked examples |
| Task status or finding | Existing plan, task list or run log, with the proof or unresolved check |

For example, if a command was renamed in one part and the alias removed in another, check the first-run example against the final interface. A passing alias test from the first part no longer settles the question.

Fold results into the existing report. State any remaining mismatch and its consequence. Skip unchanged records. Do not create a session archive, copy private notes into the repository, or treat this check as permission to sync a board, commit or publish.

When repeated revisions are blocking delivery, record which finish conditions already pass, the first unmet condition and the smallest action that could satisfy it. On return, recheck what changed before reopening completed work. See “When work keeps stalling” in `references/plan.md`.

## Pause and resume

When pausing, give the smallest useful continuation in the existing handoff. For a lesson, use the lesson notes and continuation rules in `references/explain.md`.

- Identify the goal, last verified outcome, unfinished work and blocker. For code, include the branch or worktree, revision, relevant uncommitted paths and where any saved work lives.
- Say which checks passed on that state, which failed or remain unrun, and the first useful next action with its expected result. Include any decision needed before taking it. Omit secrets and raw private logs.
- On resumption, compare the current files, revision and task record with the handoff. Recheck evidence affected by drift. For an interrupted external action, inspect the destination before retrying. If a PR already merged, verify the resulting revision and continue from there. If the outcome remains unknown, report it and avoid a duplicate action.

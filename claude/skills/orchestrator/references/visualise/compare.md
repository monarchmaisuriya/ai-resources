# Compare: baseline against proposed

Read this file in full at step 5 of `references/visualise.md`, when the input is a PR, a commit, or a branch. A walk compares behaviour (below); a map compares structure (the diff map in `references/visualise/maps.md`, rule 7), with the same baseline.

## Get both sides without touching M's checkout

Read-only, plus `git fetch`. Never `gh pr checkout`, `git checkout`, or `git switch` in M's working tree.

| Input | Baseline | Proposed | Commands |
| --- | --- | --- | --- |
| PR number `<n>` | `git merge-base <baseRefOid> <headRefOid>`; `baseRefOid` can be the base branch's current tip, which on an open PR includes commits the PR never saw | the PR's head commit | `gh pr view <n> --json baseRefOid,headRefOid,files,title,body`; `git fetch origin pull/<n>/head`; `git merge-base` |
| Commit `<sha>` | `<sha>^` | `<sha>` | `git show --stat <sha>` |
| Branch `<b>` | `git merge-base origin/<default> <b>` | the tip of `<b>` | `gh repo view --json defaultBranchRef` (gives `<default>`; never guess it); `git fetch`; `git merge-base` |

- Changed files: `git diff --name-only <base> <head>`; the hunks: `git diff <base> <head> -- <path>`.
- Whole files on each side: `git show <base>:<path>` and `git show <head>:<path>`. Read the callers and config on both sides too, not only the changed files.
- A separate worktree is used only on M's yes.
- `file:line` evidence names the side: `base:src/consumer.ts:42`, `head:src/consumer.ts:45`.

## Build and run

1. Build one model per side, with the same engine shape and the same state fields where the code allows. A field that exists on one side only is shown as `added` or `removed`.
2. Run the same scenario, the same inputs, and the same seed on both.
3. Give each log entry a stable event name, the same on both sides when it is the same behaviour (for example `created`, `archive`, `settle`). Align the two logs by event name and clock time, never by position: one extra step on one side shifts every later index and would mark a false difference. Two kinds of difference are kept apart. A **state difference** is the first aligned point where the two sides' state differs at the same clock time; it is often the cause. An **outcome difference** is the first point where a field the outcome depends on differs: the result, a side effect such as an agent left running, or whether and when the run settles. The **first divergence** is the first outcome difference. Events that happen in a different order but leave the same state are not a difference.
4. Compare the outcome separately: the final result, the time it settles, and side effects such as an agent left running. A scenario can differ in timing and still end the same; say which kind of difference it is.

## Show the difference

- **One shared timeline**, one lane per side, on one clock. Two side-by-side columns only when the walk form is not time-based.
- **The step unit.** Merge the two logs into one list by a stable merge: each side keeps its own log order; across sides, events are ordered by clock time; the event name only pairs an event on one side with the same event on the other. Two events on one side at the same clock time never swap. Next moves to the next item of that list, and both lanes show their state at that clock time. An event on one side only shows on its lane; the detail card states the other lane's state at that clock time in one plain line.
- **Jump to the difference**, in the secondary control group (`references/visualise/rendering.md`, "Widget layout"), moves straight to the first divergence. When the outcomes are the same, the card says "Same outcome on both sides" and the jump goes to the first state difference instead.
- **Opening scenario.** The widget opens on a scenario whose outcome differs between the sides, the one that best shows what the change does. Reason: a reader who sees "both sides end the same" first concludes the change does nothing. Only when no scenario differs in outcome does it open on one that differs in state, and the watch line says so.
- **Outcome.** Both outcomes show at step 0, as where the runs end (`references/visualise/rendering.md`, "Widget layout", rule 6), and again at the last step.
- The point Jump to the difference lands on is marked in the widget with the word `differs here`, the only label for it, whether the difference is in outcome or in state (colour may be added) and named in the chat text with both `file:line` references.
- States and transitions marked `added`, `removed`, or `changed`, as text.
- A short table in the chat text: aspect, baseline, proposed, different?, why it matters (core section 2.4).

## What to look for

Run the scenarios the change touches, then its neighbours:

- regressions: a scenario that ended well on the baseline and not on the proposed side;
- edge cases the change moves: boundaries, empty and maximum inputs, zero retries, a timeout equal to the deadline;
- side effects: writes, calls, events, or logs that appear or disappear;
- ordering: a different interleaving under the same seed, or a new race.

Each one is written in the chat as a finding: claim, because evidence, which means consequence (core section 2.2). A finding that needs a fix goes to Diagnose or Plan (`references/visualise.md`, "When it leads elsewhere").

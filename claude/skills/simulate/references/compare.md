# Compare: baseline against proposed

Read this file in full at workflow step 5 of `SKILL.md`, when the input is a PR, a commit, or a branch.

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
3. Give each log entry a stable event name, the same on both sides when it is the same behaviour (for example `created`, `archive`, `settle`). Align the two logs by event name and clock time, never by position: one extra step on one side shifts every later index and would mark a false difference. The first aligned entry whose time, resulting state, or output differs, or that exists on only one side, is the **first divergence**.
4. Compare the outcome separately: the final result, the time it settles, and side effects such as an agent left running. A scenario can differ in timing and still end the same; say which kind of difference it is.

## Show the difference

- Two runs side by side, or one run with a toggle; both step together.
- The first divergence is marked in the widget with the word `differs here` (colour may be added) and named in the chat text with both `file:line` references.
- States and transitions marked `added`, `removed`, or `changed`, as text.
- A short table in the chat text: aspect, baseline, proposed, different?, why it matters (core section 2.4).

## What to look for

Run the scenarios the change touches, then its neighbours:

- regressions: a scenario that ended well on the baseline and not on the proposed side;
- edge cases the change moves: boundaries, empty and maximum inputs, zero retries, a timeout equal to the deadline;
- side effects: writes, calls, events, or logs that appear or disappear;
- ordering: a different interleaving under the same seed, or a new race.

Each one is written in the chat as a finding: claim, because evidence, which means consequence (core section 2.2). A finding that needs a fix goes to Diagnose or Plan (`SKILL.md`, "When it leads elsewhere").

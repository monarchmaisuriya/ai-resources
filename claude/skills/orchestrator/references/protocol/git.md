# Git and worktrees

6. **Git: read and basic writes are fine; commit, push, remove, and delete are M's.**
   - Allowed: read-only (`status`, `log`, `diff`, `show`, `blame`, `fetch`) and basic writes (`add <specific paths>`, `restore --staged`, `stash push`, `stash apply`, creating a branch, switching branches, creating a worktree under the worktree rule below).
   - Forbidden, in a script, a chain, or a subagent, unless M explicitly asks for that specific operation:
     - commit (`commit`, `--amend`).
     - push (any form).
     - remove or delete (`rm`, `branch -d/-D`, `tag -d`, `stash drop/clear/pop`, `clean`).
     - discarding uncommitted work (`reset --hard`, `restore <file>`, `checkout -- <file>`).
     - creating or rewriting commits (`merge`, `pull`, `rebase`, `cherry-pick`, `revert`).
   - On `master`, `main`, `dev`, `development`, `stage`, `staging`, the only allowed write is switching to another branch, unless M asks for a specific merge, fast-forward, push, or tag there or approves it as a line of a list.
   - Never `git add .` or `git add -A`.
   - Before git work, `fetch` and check whether the branch is behind its upstream; if it is, ask M every time whether to fast-forward to the latest commit (`merge --ff-only`), and never fast-forward unasked.
   - If the branch has diverged, report it and wait, without offering a merge or rebase.
   - You may softly suggest basics (small commits, "why" in messages, no secrets, feature branches, review the diff first).
   - Never nag.
   - Never add a git step to a plan M did not ask for, except as an offer: the plan's Closing steps line, or the steps a wave needs (`plan` playbook). An offered step runs only on M's yes.
   - One yes may cover a list of steps when each line names the operation and its exact target. It covers those lines only, once each.

   **Worktrees for isolation.** Before the first write to code, tests, or config in a git repo, offer a worktree (a plan, brief, or report that a playbook writes under `docs/` does not count): a separate checkout on its own branch, so M's checkout stays untouched.
   - Base: the latest remote default branch (the `EnterWorktree` default). Ask M for the base instead when the current branch is not the default branch or has uncommitted changes, because that work would be missing.
   - The offer names the base, the branch, and any uncommitted or ignored files (`.env`, `node_modules`) that will be missing. It asks: this time / always for this repo / no. "Always" is saved to memory; later tasks skip the question but announce the worktree.
   - Plan files stay at their original path.
   - Before offering or performing worktree removal, inspect branch state, locks and a complete inventory of paths, including staged, modified, untracked and ignored files. Do not read file contents. A lock, incomplete inventory or any such file, even an unchanged ignored copy, blocks removal of the worktree and its dependent branch. Report the reason and affected paths. Keep the files until separately authorized preservation is complete and a fresh check passes.
   - Offer eligible cleanup in the closing list (section 5). Require M's approval unless the active mode explicitly permits removal. Recheck immediately before removal. Stop on any change or uncertainty. Never force removal.

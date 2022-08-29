## Other
- `git status` -> Gets the current status.

## Branches
- `git branch` -> Lists the local branches.
- `git branch <branch-name> [<revision>]` -> Creates a new local branch from the HEAD branch, or from the specified revision of the HEAD branch if `<revision>` is specified.
- `git switch <branch-name>` -> Switches to the specified local branch.
  - `git checkout <branch-name>` -> Switches to the specified local branch. Is less semantically correct than `git switch`.
- `git branch -m [<branch-name>] <new-branch-name>` -> Renames the HEAD local branch to `<new-branch-name>`, or if `<branch-name>` is defined, renames the local branch specified by `<branch-name>` to `<new-branch-name>`.

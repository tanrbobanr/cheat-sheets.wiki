*Commands are specified according to [RFC 5234](https://www.rfc-editor.org/rfc/rfc5234)*

## Other
- `git status` -> Gets the current status.

## Branches
- `git branch`
  - Lists the local branches.
- `git branch <branch-name> [<revision>]`
  - Creates a new local branch from the HEAD branch.
  - If **\<revision\>** is specified, creates a new branch from the specified revision of the HEAD branch.
- `git switch <branch-name>`
  - Switches to the specified local branch.
- `git branch -m [<branch-name>] <new-branch-name>`
  - Renames the HEAD local branch to **\<new-branch-name\>**.
  - If **\<branch-name\>** is defined, renames the local branch specified by **\<branch-name\>** to **\<new-branch-name\>**.
- `git push -u origin <branch-name>`
  - Publishes the HEAD branch to the remote repository under the given **\<branch-name\>**.

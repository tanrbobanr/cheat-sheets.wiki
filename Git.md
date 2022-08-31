*Command syntax is specified according to [RFC 5234](https://www.rfc-editor.org/rfc/rfc5234)*

## Settings
- `git config --global user.name "<username>"`

  - Sets the name that will identify the user in the version history.

- `git config --global user.email <email>`

  - Sets the email that will identify the user in the version history.

- `git config --global core.editor "<path> --wait"`

  - Sets the default editor to the given **\<path\>** (which should be in the system's PATH).

- `git config --global core.autocrlf (true / input)`

  - Defines how line endings are to be interpreted. Should be **true** for Windows, and **input** for Linux and macOS.

- `git config --global color.ui auto`

  - Sets the line coloring to auto, which makes the terminal easier to read.


## Staging
- `git add 1*<filename>`

  - Stages one or more files.


## Other
- `git status`

  - Gets the current status.

- `git config (--system / --global / --local) [-e]`
  
  - Lists the current config options.

  - If **-e** is included, opens the file containing config options within the default editor.


## Branches
- `git branch`

  - Lists the local branches.

- `git branch <branch> [<revision>]`

  - Creates a new local branch from the HEAD branch.

  - If **\<revision\>** is specified, creates a new branch from the specified revision of the HEAD branch.

- `git switch <local-branch>`

  - Switches to the specified local branch.

- `git branch -m [<local-branch>] <new-branch-name>`

  - Renames the HEAD local branch to **\<new-branch-name\>**.

  - If **\<local-branch\>** is defined, renames the local branch specified by **\<local-branch\>** to **\<new-branch-name\>**.

- `git push -u <remote-name> <local-branch>`

  - Publishes the HEAD branch to the remote repository under the given **\<local-branch\>** name.

- `git branch --track <local-branch> <remote-branch>`

  - Creates local branch **\<local-branch\>** based on **\<remote-branch\>** that is set up to track **\<remote-branch\>**.

- `git checkout --track <remote-branch>`

  - Creates local branch with the branch name inherited from the **\<remote-branch\>** and based on **\<remote-branch\>** that is set up to track **\<remote-branch\>**.

- `git push -d <remote-name> <remote-branch>`

  - Deletes **\<remote-branch\>** from the remote repository.

- `git branch [-d / -D] <local-branch>`

  - Deletes the specified local branch.

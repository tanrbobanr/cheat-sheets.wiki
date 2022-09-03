Specifications are defined using the ABNF (augmented Backus-Naur form) as described in RFC 5234 \[[RFC5234](https://www.rfc-editor.org/rfc/rfc5234)\] and RFC 7405 \[[RFC7405](https://www.rfc-editor.org/rfc/rfc7405)\] and uses elements from the core rules (appendix B of [RFC 5234](https://www.rfc-editor.org/rfc/rfc5234)).

## Important settings
### Core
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

- `git config --global core.protectNTFS false`
  - Default is **true**, but on windows this needs to be set to **false** so the user is allowed to pull files containing disallowed characters (e.g. **:**). These files will get automatically deleted (locally), so pushing could then become an issue. Generally, filenames should always be kept to alphanumerics and underscores.



## General
### Staging
- `git add 1*<filename>`
  - Stages one or more files.

- `git add --all`
  - Stages all new or modified files.


### Committing
- `git commit -m "<message>"`
  - Commits the currently staged items with the given message.

- `git commit -am "<message>"`
  - Commits all new or modified files with the given message without the need for staging.


### Pulling from a remote
- `git fetch`
  - Fetches changes from the remote and adds them to your local repository, but doesn't integrate them into your local branch (unlike `git pull`).

- `git pull`
  - So long as your local branch is set up to track a remote branch, this will pull any commits from the remote branch and merge them into the local branch. This is essentially the same as running `git fetch` followed by `git merge`.


### Push to a remote
- `git push`
  - So long as your local branch is set up to track a remote branch, this will push any local commits to the remote branch.


### Other
- `git status`
  - Gets the current status.

- `git config (--system / --global / --local) [-e]`
  - Lists the current config options.
  - If **-e** is included, opens the file containing config options within the default editor.


## Branches
### Get a branch
- `git branch`
  - Lists the local branches.

- `git branch <branch> [<revision>]`
  - Creates a new local branch from the HEAD branch.
  - If **\<revision\>** is specified, creates a new branch from the specified revision of the HEAD branch.

- `git branch -v`
  - Prints an in-depth list of all branches showing current revision, ahead/behind, etc.



### Switch to another branch
- `git switch <local-branch>`
  - Switches to the specified local branch.



### Rename a branch
- `git branch -m [<local-branch>] <new-branch-name>`
  - Renames the HEAD local branch to **\<new-branch-name\>**.
  - If **\<local-branch\>** is defined, renames the local branch specified by **\<local-branch\>** to **\<new-branch-name\>**.



### Publish a local branch
- `git push -u <remote-name> <local-branch>`
  - Publishes the HEAD branch to the remote repository under the given **\<local-branch\>** name.



### Set up tracking to a remote branch
- `git branch --track <local-branch> <remote-branch>`
  - Creates local branch **\<local-branch\>** based on **\<remote-branch\>** that is set up to track **\<remote-branch\>**.

- `git checkout --track <remote-branch>`
  - Creates local branch with the branch name inherited from the **\<remote-branch\>** and based on **\<remote-branch\>** that is set up to track **\<remote-branch\>**.



### Delete a branch
- `git push -d <remote-name> <remote-branch>`
  - Deletes **\<remote-branch\>** from the remote repository.

- `git branch [-d / -D] <local-branch>`
  - Deletes the specified local branch.


### Merge branches
- `git merge <branch>`
  - Merges divergent commits from **\<branch\>** into the HEAD branch in a merge commit.

- `git rebase <branch>`
  - Similar to merge, but doesn't create a distinct merge commit (histories are concatenated).


### Compare branches
- `git log <branch-1>..<branch-2>`
  - Shows which commits are in **\<branch-2\>** and not in **\<branch-1\>**.
  
- `git log <branch-1>...<branch-2>`
  - Shows which commits are in **\<branch-2\>** and not in **\<branch-1\>**, as well as those which are int **\<branch-1\>** and not in **\<branch-2\>**.

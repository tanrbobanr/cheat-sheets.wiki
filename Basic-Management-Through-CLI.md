Specifications are defined using the ABNF (augmented Backus-Naur form) as described in RFC 5234 \[[RFC5234](https://www.rfc-editor.org/rfc/rfc5234)\] and RFC 7405 \[[RFC7405](https://www.rfc-editor.org/rfc/rfc7405)\] and uses elements from the core rules (appendix B of [RFC 5234](https://www.rfc-editor.org/rfc/rfc5234)).

*All of the below have the UNIX command, followed by the Windows CMD equivalent.*

*For UNIX systems, more information on a command can be acquired by running `<command> -h`. On Windows systems, more information on a command can be acquired by running `help <command>`. Additionally, it is important to note that paths use forward slashes (`/`) on UNIX systems, and back slashes (`\`) on Windows systems.*

## Information
- `pwd` / `cd`

  - Prints the current working directory.

- `cat <path>` / `type <path>`

  - Prints the content of the file at the given path.


## Navigation
- `cd <path>` / `cd <path>`

  - Changes the directory to the given path, which can be either absolute or relative.

- `ls` / `dir`

  - Lists the files and folders in the current working directory.

- `find <search-path> -name <name>` / `dir /s <search-path>\<name>`

  - Prints a list of all files or directories (and the paths to them) that match **\<name\>** and are any-depth files/directories of **\<search-path\>**.

## File Manipulation
- `echo` / `echo`

  - Can be used to create a simple file.

- `mv <path-from> <path-to>` / `move <path-from> <path-to>`

  - Moves a file from one directory to another directory. The filename at **\<path-to\>** can be different, in which case the file will be renamed during the process. This means that using the same path for both **\<path-from\>** and **\<path-to\>** allows you to rename files.

- `cp <path-from> <path-to>` / `copy <path-from> <path-to>`

  - Copies the file from **\<path-from\>** to the directory in **\<path-to\>**. In UNIX systems, the **-R** parameter must be used if the user wishes to recursively copy an entire directory.

- `mkdir <dir-name>` / `mkdir <dir-name>`

  - Makes a directory with the name defined by **\<dir-name\>** within the current working directory.

- `rmdir <dir-name>` / `rmdir <dir-name>`

  - Removes a directory with the name defined by **\<dir-name\>** within the current working directory.

- `rm <path>` / `del <path>`

  - Removes the file or directory specified by **\<path\>**. In UNIX system, the **-R** parameter must be used if the user wishes to recursively delete an entire directory.


grep
df
du
head
tail
diff
chmod
chown
kill
wget
uname
top
zip
unzip

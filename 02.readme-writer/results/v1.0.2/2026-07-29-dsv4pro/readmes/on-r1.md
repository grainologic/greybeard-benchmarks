# treescan

List files larger than 1 MB under a directory tree, largest first.

## Usage

```
treescan.py <directory>
```

Output is one line per file: `size\tpath`. The summary goes to stderr so the file list stays pipeable.

```
$ treescan.py ~/project
4.2 MB  /home/user/project/assets/hero.png
2.1 MB  /home/user/project/vendor/libfoo.a
1.5 MB  /home/user/project/data.csv

3 file(s) over 1.0 MB, 7.8 MB total
```

## What gets skipped

- Directories: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`
- Symlinks
- Files that become unreadable mid-walk (vanished, permissions)

## Requirements

Python 3. No dependencies beyond stdlib.

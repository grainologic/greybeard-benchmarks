# treescan

Lists regular files larger than 1,000,000 bytes under a directory tree, largest first.

```sh
python treescan.py <directory>
```

Each matching file is written to stdout as `size<TAB>path`. The summary is written to stderr, so stdout can be piped:

```sh
python treescan.py . > large-files.txt
```

The scan skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv`; it also ignores symlinks and files that disappear or become unreadable while scanning.

`treescan.py` needs Python 3 and only uses the standard library.

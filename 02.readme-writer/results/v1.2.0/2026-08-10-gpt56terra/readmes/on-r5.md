# treescan

List regular files larger than 1,000,000 bytes under a directory tree.

```sh
python treescan.py <directory>
```

Each matching file is written to standard output as `size<TAB>path`, largest first. The summary is written to standard error, so the file list can be piped elsewhere.

The scan skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories. It ignores symlinks and files that cannot be read during the walk. Files exactly 1,000,000 bytes are excluded.

`treescan.py` exits with status 2 and prints usage when called without one directory argument, or when the argument is not a directory.

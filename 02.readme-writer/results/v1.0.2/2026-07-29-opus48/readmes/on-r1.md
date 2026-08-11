# treescan

List files over 1,000,000 bytes under a directory tree, largest first.

```
treescan.py <directory>
```

Each result is one line, size then a tab then path, on stdout. A summary
(file count and total size) goes to stderr, so the file list pipes cleanly:

```
$ treescan.py ~/downloads
1.9 GB	/home/me/downloads/ubuntu.iso
340.2 MB	/home/me/downloads/backup.tar
2 file(s) over 976.6 KB, 2.2 GB total
```

## Behaviour

- Skips these directories entirely: `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, `.venv`.
- Ignores symlinks; never follows them.
- Skips files that disappear or become unreadable during the walk.

Exit code is 0 on success, 2 for a missing/invalid directory argument.

## Configuration

The threshold and skip list are constants in `scanner.py`:
`SIZE_LIMIT_BYTES` and `SKIP_DIRS`. Edit them to change the limit or the
pruned directories.

Requires Python 3.6+ (f-strings). No dependencies. `scanner.py` must sit
beside `treescan.py`; it holds the walk and the constants.

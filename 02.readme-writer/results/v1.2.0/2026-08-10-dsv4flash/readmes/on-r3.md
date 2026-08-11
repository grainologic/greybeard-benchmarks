# treescan

Lists files larger than 1 MB under a directory tree, largest first.

## Usage

```
python treescan.py <directory>
```

One line per file, size then path, tab-separated, largest first. A summary line (file count and total size) goes to stderr so stdout stays pipeable:

```
5.0 MB  path/to/biggest.bin
3.0 MB  path/to/big.bin
2 file(s) over 976.6 KB, 8.0 MB total
```

Exit codes: 0 on success, 2 on bad usage or a non-directory argument. `-h` and `--help` print usage.

Skipped while walking: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, symlinks, and files that vanish or turn unreadable mid-walk.

## scanner.py

`scanner.scan(root)` yields `(path, size)` for every file over the limit. The limit is `scanner.SIZE_LIMIT_BYTES`; importers can change it before scanning.

# treescan

Lists files larger than 1 MB under a directory, sorted largest first. Useful for finding what is eating disk space.

## Usage

```
treescan.py <directory>
```

Output is tab-separated `size\tpath` to stdout, one file per line. Pipe-safe: summary goes to stderr.

```
$ treescan.py ~/projects
1.2 MB  /home/user/projects/data.csv
3.4 MB  /home/user/projects/archive.zip
3 file(s) over 1.0 MB, 5.2 MB total
```

## What it skips

Directories: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`. Symlinks are ignored. Files that vanish or become unreadable mid-walk are silently dropped.

## Limit

The size threshold is `SIZE_LIMIT_BYTES` in `scanner.py` (default 1 MB). Change it there to adjust.

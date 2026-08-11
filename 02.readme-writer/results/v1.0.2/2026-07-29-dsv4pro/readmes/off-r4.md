# treescan

A fast, no-dependency CLI tool for finding large files.

Treescan walks a directory tree and reports every file larger than **1 MB**, sorted from largest to smallest, with human-readable sizes. The file list goes to stdout (pipeable), and a one-line summary goes to stderr.

## Why?

Sometimes you need to know what is eating disk space *right now*. Treescan gives you a quick answer without needing `du`, `ncdu`, or anything else installed.

## Usage

```bash
# Scan the current directory
python treescan.py .

# Scan a specific path
python treescan.py /some/directory

# Pipe just the biggest offenders to head
python treescan.py ~/ | head -5

# Redirect the clean file list to a file
python treescan.py /data > large-files.tsv
```

**Output** is tab-separated, one file per line:

```
12.4 MB   /home/user/projects/data.csv
2.1 MB    /home/user/projects/images/banner.png
1.5 MB    /home/user/projects/archive.tar.gz
```

A summary line is printed to **stderr**:

```
3 file(s) over 1.0 MB, 16.0 MB total
```

## Skipped directories

These directories are never walked (they hold generated or vendored content):

| Directory | Reason |
|-----------|--------|
| `.git`, `.hg`, `.svn` | Version control internals |
| `node_modules` | JavaScript package cache |
| `__pycache__` | Python bytecode cache |
| `.venv` | Python virtual environments |

## Configuring the size limit

Edit `SIZE_LIMIT_BYTES` in `scanner.py` to change the threshold:

```python
SIZE_LIMIT_BYTES = 500_000   # 500 KB
SIZE_LIMIT_BYTES = 100_000_000  # 100 MB
```

## Files

| File | Purpose |
|------|---------|
| `scanner.py` | Core library — `scan(root)` yields `(path, size)` tuples for large files |
| `treescan.py` | CLI entry point — sorts results and prints human-readable output |

## License

This project is provided as-is. Do whatever you want with it.

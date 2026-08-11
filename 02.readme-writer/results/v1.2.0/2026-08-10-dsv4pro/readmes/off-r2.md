# treescan

Scan a directory tree and list every file larger than 1 MB, sorted largest-first.

## Quick start

```bash
# Scan the current directory
python3 treescan.py .

# Scan a specific directory
python3 treescan.py ~/projects/large-repo

# Pipe the file list to another tool
python3 treescan.py /data | head -20
```

## What it does

`treescan` walks a directory tree and reports every file that exceeds **1 MB**. Results are printed one per line as `size<TAB>path`, sorted from largest to smallest. A one-line summary (file count + total size) is printed to stderr, so the main output remains pipeable.

## Skipped directories

These directories are never entered, making scans fast even in large codebases:

| Directory        | Reason                  |
| ---------------- | ----------------------- |
| `.git`           | Git history             |
| `.hg`, `.svn`    | Other VCS metadata      |
| `node_modules`   | npm packages            |
| `__pycache__`    | Python bytecode         |
| `.venv`          | Python virtualenv       |

Symlinks are also skipped.

## API

The scanning logic is also available as a library:

```python
import scanner

for path, size in scanner.scan("/some/dir"):
    print(f"{size} bytes — {path}")
```

`scanner.scan(root)` is a generator that yields `(path, size)` tuples for files under `root` larger than `scanner.SIZE_LIMIT_BYTES` (default: 1,000,000).

## Configuration

To change the size threshold, edit `SIZE_LIMIT_BYTES` at the top of `scanner.py`. To ignore additional directories, add them to the `SKIP_DIRS` set.

## License

This project is provided as-is, free of any licensing restrictions.

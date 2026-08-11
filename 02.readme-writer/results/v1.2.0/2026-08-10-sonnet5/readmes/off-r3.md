# treescan

A small command-line tool that scans a directory tree and lists all files
larger than a configurable size limit — handy for hunting down what's
bloating a repo or disk.

## Files

- `treescan.py` — CLI entry point. Walks a directory, prints results.
- `scanner.py` — Core scanning logic, reusable as a library.

## Usage

```sh
python treescan.py <directory>
```

Example:

```sh
$ python treescan.py .
12.4 MB   ./dist/bundle.js
3.2 MB    ./assets/logo.png
1.1 MB    ./data/sample.csv
3 file(s) over 1000.0 KB, 16.7 MB total
```

- Output is one line per file: **size** (tab-separated) then **path**,
  sorted largest first, printed to stdout — so it's easy to pipe or
  redirect.
- A one-line summary (file count and total size) is printed to stderr,
  keeping stdout clean for piping.

## Behavior

- **Size limit**: files larger than `SIZE_LIMIT_BYTES` (1,000,000 bytes,
  defined in `scanner.py`) are reported.
- **Skipped directories**: `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, and `.venv` are pruned from the walk automatically.
- **Symlinks** are ignored (not followed or reported).
- **Errors are tolerated**: files that disappear or become unreadable
  mid-scan are silently skipped rather than crashing the scan.

## Exit codes

- `0` — success
- `2` — invalid usage (wrong number of arguments, or the given path is
  not a directory)

## Using as a library

`scanner.scan(root)` is a generator yielding `(path, size)` tuples for
every oversized file under `root`, so you can reuse it in other scripts:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

## Requirements

Python 3, no external dependencies.

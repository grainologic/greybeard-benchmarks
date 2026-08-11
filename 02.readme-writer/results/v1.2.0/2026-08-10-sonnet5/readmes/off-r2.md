# treescan

A small command-line tool that finds large files hiding in a directory
tree. It walks a directory recursively and reports every file over 1 MB,
sorted largest first, so you can quickly spot what's bloating a repo or
disk.

## Usage

```
python treescan.py <directory>
```

Example:

```
$ python treescan.py .
12.4 MB	./data/dump.sql
3.2 MB	./assets/video.mp4
1.1 MB	./build/bundle.js
3 file(s) over 1.0 MB, 16.7 MB total
```

- The file list (size + path, tab-separated) is printed to **stdout**,
  making it easy to pipe into other tools (`grep`, `sort`, `awk`, etc.).
- A one-line summary (file count and total size) is printed to
  **stderr**, so it won't interfere with piped output.

## How it works

- `scanner.py` contains the core `scan()` generator, which walks the
  directory tree with `os.walk`, skips common noise directories
  (`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`),
  ignores symlinks, and yields `(path, size)` for every file larger
  than the configured size limit (default: 1,000,000 bytes).
- `treescan.py` is the CLI entry point. It validates arguments, calls
  `scanner.scan()`, sorts the results by size (descending), formats
  sizes in human-readable units (B/KB/MB/GB), and prints the report.

Files or directories that disappear or become unreadable mid-scan are
silently skipped rather than causing a crash.

## Requirements

- Python 3 (no external dependencies)

## Configuration

The size threshold is set via `SIZE_LIMIT_BYTES` in `scanner.py`
(default `1_000_000` bytes = ~976.6 KB). Edit this constant to change
the cutoff.

## Exit codes

- `0` — success
- `2` — invalid usage (missing/extra arguments, or the given path is
  not a directory)

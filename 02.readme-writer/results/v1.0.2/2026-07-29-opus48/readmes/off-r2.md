# treescan

A tiny command-line utility that finds large files in a directory tree.

`treescan` walks a directory and reports every file larger than 1 MB,
sorted from largest to smallest. It's useful for tracking down what's
eating disk space in a project or folder.

## Usage

```
./treescan.py <directory>
```

Or invoke it with Python explicitly:

```
python3 treescan.py <directory>
```

### Example

```
$ ./treescan.py ~/projects/myapp
12.4 MB	/home/me/projects/myapp/assets/demo.mp4
3.1 MB	/home/me/projects/myapp/data/dump.sql
1.8 MB	/home/me/projects/myapp/build/bundle.js
3 file(s) over 1.0 MB, 17.3 MB total
```

## Output

- The **file list** is printed to `stdout`, one file per line as
  `size<TAB>path`, largest first. This keeps the output clean and
  pipeable (e.g. into `head`, `grep`, or a file).
- A **summary** — the number of matching files and their combined
  size — is printed to `stderr`, so it doesn't interfere with piping
  the file list.

## Behavior

- **Size threshold:** only files larger than 1,000,000 bytes (1 MB)
  are reported. This is set by `SIZE_LIMIT_BYTES` in `scanner.py`.
- **Skipped directories:** generated and vendored directories are
  pruned during the walk, since their large files are rarely what
  you're looking for:
  `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- **Symlinks** are ignored.
- Files that disappear or become unreadable mid-walk are silently
  skipped rather than crashing the scan.

## Exit codes

| Code | Meaning                                          |
|------|--------------------------------------------------|
| `0`  | Scan completed successfully                      |
| `2`  | Bad usage, or the argument is not a directory    |

## Files

- `treescan.py` — command-line entry point: argument handling,
  sorting, formatting, and output.
- `scanner.py` — the core `scan()` generator that walks the tree and
  yields `(path, size)` pairs for oversized files.

## Requirements

Python 3 (standard library only — no dependencies).

## Configuration

To change the size threshold or the set of skipped directories, edit
the constants at the top of `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

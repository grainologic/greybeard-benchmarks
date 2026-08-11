# treescan

A small command-line tool that finds large files in a directory tree.

It walks a directory, skips common vendor/generated directories, and
reports every file over a size limit — largest first — so you can
quickly spot what's eating up disk space or bloating a repository.

## Usage

```
python3 treescan.py <directory>
```

Example:

```
$ python3 treescan.py .
12.3 MB   ./data/dump.sql
3.1 MB    ./assets/video.mp4
1.2 MB    ./build/bundle.js
3 file(s) over 976.6 KB, 16.6 MB total
```

- The file list (size + path) is printed to **stdout**, one file per
  line, sorted largest to smallest — making it easy to pipe into other
  tools (`grep`, `head`, `awk`, etc.).
- A one-line summary (file count and total size) is printed to
  **stderr**, so it won't interfere with piped output.

## Behavior

- **Size limit:** files larger than 1,000,000 bytes (~976.6 KB) are
  reported. This is configured via `SIZE_LIMIT_BYTES` in `scanner.py`.
- **Skipped directories:** the following directories are pruned from
  the walk entirely, since they're typically generated or vendored
  content:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`
- **Symlinks** are ignored (not followed or reported).
- Files that disappear or become unreadable mid-scan are silently
  skipped rather than causing an error.

## Files

- `treescan.py` — command-line entry point; formats and prints results.
- `scanner.py` — core scanning logic (`scan(root)` generator that
  yields `(path, size)` tuples for oversized files).

## Requirements

- Python 3
- No external dependencies (standard library only)

## Exit codes

- `0` — success
- `2` — invalid usage (wrong number of arguments, or the given path is
  not a directory)

# treescan

Find large files in a directory tree. `treescan` walks a directory and lists
every file larger than 1 MB, sorted from largest to smallest.

## Usage

```
./treescan.py <directory>
```

Example:

```
$ ./treescan.py ~/projects
14.2 MB	/home/me/projects/data/dump.sql
3.1 MB	/home/me/projects/assets/video.mp4
1.5 MB	/home/me/projects/build/bundle.js
```

A summary line is written to stderr:

```
3 file(s) over 1.0 MB, 18.8 MB total
```

## Output format

- **stdout** — one line per file: human-readable size, a tab, then the path.
  The largest file comes first, so the list stays clean when piped to other
  tools (e.g. `./treescan.py . | head`).
- **stderr** — a summary of the file count, size threshold, and total size.

## Behavior

- The size threshold is **1,000,000 bytes** (`SIZE_LIMIT_BYTES` in
  `scanner.py`). Only files strictly larger than this are reported.
- The following directories are pruned and never descended into:
  `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- Symlinks are ignored.
- Files that disappear or become unreadable during the walk are silently
  skipped.

## Exit codes

| Code | Meaning                                             |
|------|-----------------------------------------------------|
| `0`  | Scan completed successfully.                        |
| `2`  | Bad arguments, `-h`/`--help`, or path is not a dir. |

## Requirements

Python 3 with no external dependencies.

## Files

- `treescan.py` — command-line entry point: argument handling, sorting, and
  output formatting.
- `scanner.py` — the directory walk that yields `(path, size)` pairs; holds
  the size limit and skip-list configuration.

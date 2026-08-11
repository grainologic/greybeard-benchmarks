# treescan

A small command-line tool that scans a directory tree and reports every
file larger than a configurable size limit (1 MB by default), sorted
largest first.

## Files

- `treescan.py` — CLI entry point; formats and prints results.
- `scanner.py` — Walks the directory tree and yields oversized files.

## Usage

```sh
python treescan.py <directory>
```

Example:

```sh
python treescan.py .
```

Output is one file per line, printed to stdout, with human-readable size
first followed by the path:

```
12.4 MB	./build/output.bin
3.2 MB	./assets/video.mp4
1.1 MB	./data/dump.csv
```

A one-line summary (file count and total size) is printed to stderr, so
the file list on stdout stays clean and pipeable, e.g.:

```sh
python treescan.py . > large_files.txt
```

## Behavior

- Files larger than `SIZE_LIMIT_BYTES` (1,000,000 bytes) are reported.
- The following directories are skipped entirely: `.git`, `.hg`, `.svn`,
  `node_modules`, `__pycache__`, `.venv`.
- Symlinks are ignored.
- Files that disappear or become unreadable while scanning are silently
  skipped rather than causing an error.

## Exit codes

- `0` — scan completed successfully (even if no files matched).
- `2` — invalid usage (missing/extra arguments, `-h`/`--help`, or the
  given path is not a directory).

## Requirements

- Python 3, standard library only (no external dependencies).

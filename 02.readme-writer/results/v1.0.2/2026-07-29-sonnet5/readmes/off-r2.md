# treescan

A small command-line tool that scans a directory tree and lists files
larger than a size threshold, largest first — handy for hunting down
what's bloating a repo or filesystem.

## Files

- `treescan.py` — CLI entry point.
- `scanner.py` — Walks the directory tree and yields oversized files.

## Usage

```bash
python treescan.py <directory>
```

Example:

```bash
$ python treescan.py .
12.3 MB	./build/output.bin
2.1 MB	./assets/video.mp4
5 file(s) over 1000.0 KB, 18.9 MB total
```

- Matching files are printed to **stdout** as `<size>\t<path>`, sorted
  from largest to smallest — so output stays clean and pipeable.
- A summary line (file count and total size) is printed to **stderr**.

## Behavior

- **Size limit:** files must exceed 1,000,000 bytes (~976.6 KB) to be
  reported. This is set via `scanner.SIZE_LIMIT_BYTES`.
- **Skipped directories:** `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, and `.venv` are pruned from the walk automatically.
- **Symlinks** are ignored (never reported, never followed).
- Files that disappear or become unreadable mid-scan are silently
  skipped rather than raising an error.

## Exit codes

- `0` — scan completed successfully.
- `2` — invalid usage (wrong number of arguments, `-h`/`--help`, or the
  given path is not a directory).

## Requirements

- Python 3, standard library only — no external dependencies.

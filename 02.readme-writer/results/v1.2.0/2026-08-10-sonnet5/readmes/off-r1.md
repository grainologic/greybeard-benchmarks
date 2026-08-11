# treescan

Find large files hiding in a directory tree.

`treescan.py` walks a directory recursively and lists every file over 1 MB,
sorted largest first, so you can quickly spot what's bloating a project or
disk.

## Usage

```bash
python treescan.py <directory>
```

Example:

```bash
$ python treescan.py .
15.2 MB	./assets/video.mp4
3.4 MB	./build/bundle.js
1.1 MB	./data/dump.sql
3 file(s) over 1000000 B, 19.7 MB total
```

- Each result line is printed as `<size>\t<path>`, largest files first, on
  stdout — so you can pipe or redirect the file list without picking up the
  summary.
- A one-line summary (file count and total size) is printed to stderr.

## Behavior

- **Size limit:** files larger than 1,000,000 bytes (1 MB) are reported.
  Change `SIZE_LIMIT_BYTES` in `scanner.py` to adjust it.
- **Skipped directories:** `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, and `.venv` are pruned from the walk since they're
  typically vendored/generated and not useful to inspect.
- **Symlinks** are ignored, not followed.
- Files that disappear or become unreadable mid-scan are silently skipped
  rather than causing a crash.

## Exit codes

- `0` — scan completed successfully (even if no large files were found).
- `2` — invalid usage (missing/extra arguments, `-h`/`--help`, or the given
  path is not a directory).

## Files

- `treescan.py` — CLI entry point: parses arguments, runs the scan, and
  formats output.
- `scanner.py` — core scanning logic (`scan()` generator) and the
  configurable `SIZE_LIMIT_BYTES` / `SKIP_DIRS` constants.

## Requirements

Python 3, standard library only — no external dependencies.

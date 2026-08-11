# treescan

A tiny Python utility that walks a directory tree and lists every file
exceeding **1 MB**, sorted largest-first.

The file list is printed to stdout (one file per line, tab-separated:
`human-readable-size \t path`) so you can pipe it directly into other
commands. Summary statistics go to stderr.

## Usage

```
treescan.py <directory>
```

### Example

```bash
$ python treescan.py ~/projects
12.4 MB  /home/user/projects/data/archive.zip
3.2 MB   /home/user/projects/assets/banner.png
1.5 MB   /home/user/projects/some-large-log.log

3 file(s) over 1.0 MB, 17.1 MB total
```

## What it skips

- **Small files** — anything ≤ 1 MB.
- **Common noise directories** — `.git`, `.hg`, `.svn`,
  `node_modules`, `__pycache__`, `.venv` (edit `SKIP_DIRS` in
  `scanner.py` to customise).
- **Symlinks** — they are ignored to avoid double-counting.
- **Unreadable / vanished files** — silently skipped.

## Files

| File | Purpose |
|---|---|
| `treescan.py` | CLI entry point, argument parsing, formatting. |
| `scanner.py` | Core walk logic, size threshold, directory pruning. |

## Notes

- Requires **Python 3** (no external dependencies).
- The 1 MB threshold is defined as `SIZE_LIMIT_BYTES` in `scanner.py`.
  Change it if you need a different cutoff.

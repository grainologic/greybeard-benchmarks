# treescan

Lists files over 1,000,000 bytes under a directory tree, largest first.

## Usage

```
python treescan.py <directory>
```

Example, on a tree holding a 2.5 MB and a 1.2 MB file:

```
$ python treescan.py demo
2 file(s) over 976.6 KB, 3.5 MB total
2.4 MB	demo\big.bin
1.1 MB	demo\sub\mid.bin
```

The file list goes to stdout as `size<TAB>path`, so it pipes. The count line
goes to stderr; `2>/dev/null` drops it.

Exit codes: 0 on a completed scan, 2 for a missing argument, `-h`/`--help`, or
a path that is not a directory.

## What it skips

- Directories named `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`
- Symlinks
- Files that raise `OSError` on `getsize` (deleted or unreadable mid-walk)

## Changing the limit

Edit `SIZE_LIMIT_BYTES` in `scanner.py`. There is no flag for it.

## Files

- `treescan.py` - argument handling, sorting, size formatting, output
- `scanner.py` - the walk; `scan(root)` yields `(path, size)` pairs

Requires Python 3.6+ for f-strings. No third-party packages.

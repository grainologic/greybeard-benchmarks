# treescan

Lists files over 1,000,000 bytes under a directory tree, largest first.

```
$ python treescan.py .
1.4 MB	.\docs\images\exy.png
1 file(s) over 976.6 KB, 1.4 MB total
```

The file list goes to stdout as `size<TAB>path`, so it pipes. The count and
total go to stderr. Sizes are printed in binary units, which is why the
1,000,000 byte limit reads as 976.6 KB.

Exit codes: 0 on success, 2 for a missing or non-directory argument.

## What it skips

- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv` (pruned, not descended into)
- symlinks
- files that disappear or become unreadable during the walk

## Changing the limit

Edit `SIZE_LIMIT_BYTES` in `scanner.py`. There is no flag for it.

`scanner.scan(root)` is importable on its own and yields `(path, size)` pairs
in walk order.

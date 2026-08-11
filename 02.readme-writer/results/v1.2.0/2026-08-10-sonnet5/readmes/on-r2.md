# treescan

Find files over 1 MB under a directory tree.

## Usage

```
python treescan.py <directory>
```

Prints one line per oversized file, largest first, as `size<TAB>path`.
A count and total go to stderr, so stdout stays pipeable:

```
$ python treescan.py .
1.9 MB	testroot\big.bin
1 file(s) over 976.6 KB, 1.9 MB total
```

Exits 2 with a usage message if the argument is missing or not a directory.

## Notes

- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- Skips symlinks and files that vanish or turn unreadable mid-walk.
- Size limit is 1,000,000 bytes, set by `scanner.SIZE_LIMIT_BYTES`.

# treescan

Lists files larger than 1 MB under a directory tree.

## Usage

```
python3 treescan.py <directory>
```

Prints one line per oversized file to stdout, size then path, largest first:

```
15.2 MB	./build/output.bin
1.3 MB	./assets/photo.png
2 file(s) over 976.6 KB, 16.5 MB total
```

The summary line (count and total size) goes to stderr, so stdout stays
pipeable to `sort`, `grep`, etc.

Exit status is 2 with a usage message if the argument is missing, `-h`/`--help`
is passed, or the path is not a directory. Otherwise 0.

## Behavior

- Size limit is 1,000,000 bytes, set by `SIZE_LIMIT_BYTES` in `scanner.py`.
- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv` directories.
- Skips symlinks.
- Skips files that vanish or become unreadable mid-walk instead of failing.

## Files

- `scanner.py`: walks the tree, yields `(path, size)` for files over the limit.
- `treescan.py`: CLI entry point, formats and prints results.

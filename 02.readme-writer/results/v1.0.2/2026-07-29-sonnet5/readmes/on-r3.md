# treescan

List files larger than 1 MB under a directory tree.

## Usage

```
python treescan.py <directory>
```

Prints one line per oversized file to stdout, size then path, largest
first:

```
12.3 MB	./build/output.bin
2.0 MB	./data/dump.csv
2 file(s) over 976.6 KB, 14.3 MB total
```

The summary line goes to stderr, so stdout stays pipeable:

```
python treescan.py . | grep '\.bin$'
```

Exit code is 2 for a missing or invalid argument, 0 otherwise.

## Behavior

- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- Skips symlinks.
- Skips files that vanish or become unreadable mid-walk.
- Size limit is fixed at 1,000,000 bytes (`scanner.SIZE_LIMIT_BYTES`).

## Files

- `treescan.py`: CLI entry point.
- `scanner.py`: directory walk, yields `(path, size)` for files over the limit.

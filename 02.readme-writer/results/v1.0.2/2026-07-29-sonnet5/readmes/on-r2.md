# treescan

List files larger than 1 MB under a directory tree.

## Usage

```
python3 treescan.py <directory>
```

Output is one line per file on stdout, largest first:

```
12.3 MB	./dist/bundle.js
2.1 MB	./data/fixture.csv
2 file(s) over 1000.0 KB, 14.4 MB total
```

The summary line goes to stderr, so the file list stays pipeable:

```
python3 treescan.py . | cut -f2
```

Exit code is 2 for missing argument, `-h`/`--help`, or a non-directory
path; 0 otherwise.

## Behaviour

- Size limit is 1,000,000 bytes, fixed in `scanner.SIZE_LIMIT_BYTES`.
- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- Skips symlinks and files that vanish or become unreadable mid-walk.

## Files

- `scanner.py`: walks the tree, yields `(path, size)` pairs over the limit.
- `treescan.py`: CLI entry point, formats and sorts the output.

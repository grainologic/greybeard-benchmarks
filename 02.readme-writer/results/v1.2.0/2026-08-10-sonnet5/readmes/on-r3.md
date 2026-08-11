# treescan

List files larger than 1 MB under a directory tree.

## Usage

```
py treescan.py <directory>
```

Prints one line per oversized file to stdout, size then path, largest first:

```
2.3 MB  build/output.bin
1.1 MB  vendor/lib.so
```

A one-line summary (count and total size) goes to stderr, so stdout stays
pipeable:

```
2 file(s) over 976.6 KB, 3.4 MB total
```

Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, and
symlinks. Files that vanish or turn unreadable mid-walk are skipped.

Exits 2 on missing/wrong args or a non-directory path, 0 otherwise.

## Files

- `treescan.py`: CLI entry point.
- `scanner.py`: the walk (`scan`) and the size limit (`SIZE_LIMIT_BYTES`,
  1,000,000 bytes).

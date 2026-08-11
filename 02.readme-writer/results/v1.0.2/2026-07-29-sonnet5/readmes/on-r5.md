# treescan

List files larger than 1 MB under a directory tree, largest first.

## Usage

```
python treescan.py <directory>
```

Prints one line per oversized file to stdout, `size<TAB>path`, sorted largest
first. A one-line summary (file count and total size) goes to stderr, so
stdout stays pipeable:

```
$ python treescan.py .
2.3 MB  ./build/bundle.js
1.1 MB  ./assets/logo.png
2 file(s) over 976.6 KB, 3.4 MB total
```

Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, and
symlinks. Files that disappear or become unreadable mid-scan are skipped
rather than raising.

## Files

- `treescan.py`: CLI entry point, argument handling, and output formatting.
- `scanner.py`: `scan(root)` generator that walks the tree and yields
  `(path, size)` for files over `SIZE_LIMIT_BYTES` (1,000,000 bytes).

## Requirements

Python 3, standard library only.

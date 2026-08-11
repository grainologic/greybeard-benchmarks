# treescan

List files above a size threshold under a directory tree. Output is one
line per file, largest first. A summary line goes to stderr so the file
list stays pipeable.

```
$ python treescan.py /some/project
12.3 MB	/some/project/data/export.sql
 3.1 MB	/some/project/assets/logo.png
 1.2 MB	/some/project/vendor/bundle.js
3 file(s) over 1.0 MB, 16.6 MB total
```

## Usage

```
python treescan.py <directory>
```

The size threshold is 1 MB (hardcoded). The scanner skips `.git`,
`node_modules`, `__pycache__`, and similar directories that hold
generated or vendored content.

## Files

- `scanner.py` -- library that walks a tree and yields `(path, size)` for
  files over the threshold. Ignores symlinks and handles files that
  vanish mid-walk.
- `treescan.py` -- CLI entry point.

## Dependencies

Python 3 stdlib only (`os`, `sys`).

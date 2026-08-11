# treescan

A tiny command-line tool that finds large files in a directory tree.

It walks a directory recursively and lists every file bigger than 1 MB,
sorted from largest to smallest. Common vendor/generated directories
(`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`) are skipped
automatically, and symlinks are ignored.

## Usage

```bash
python treescan.py <directory>
```

Example:

```bash
python treescan.py .
```

Output (one file per line, largest first):

```
12.4 MB	./dist/bundle.js
3.2 MB	./assets/logo.png
1.1 MB	./data/sample.csv
3 file(s) over 1000000 B, 16.7 MB total
```

- **stdout** contains only the file list (`size<TAB>path`), so it's safe
  to pipe into other tools (e.g. `treescan.py . | sort`).
- **stderr** contains a summary line with the total count and combined
  size of the matched files.

If the argument is missing, invalid, or `-h`/`--help` is passed, usage
help is printed to stderr and the script exits with status `2`.

## Files

- `treescan.py` — command-line entry point; formats and prints results.
- `scanner.py` — core scanning logic; yields `(path, size)` tuples for
  files exceeding the size limit (`scanner.SIZE_LIMIT_BYTES`, default
  1,000,000 bytes).

## Requirements

Python 3 (standard library only, no external dependencies).

## Customization

To change the size threshold, edit `SIZE_LIMIT_BYTES` in `scanner.py`.
To skip additional directories, add their names to `SKIP_DIRS` in the
same file.

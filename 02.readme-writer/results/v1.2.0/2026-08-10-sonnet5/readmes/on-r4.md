# treescan

List files larger than 1 MB under a directory tree.

## Usage

```
python treescan.py <directory>
```

Output is one line per file, `size<TAB>path`, largest first, sorted by
size descending. A summary line (`N file(s) over 976.6 KB, total`) goes
to stderr, so stdout stays pipeable:

```
$ python treescan.py . > big-files.txt
3 file(s) over 976.6 KB, 4.2 MB total
```

Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`,
and symlinks. Files that vanish or become unreadable mid-scan are
skipped rather than raising.

Exits 2 with a usage message if the argument is missing or not a
directory, 0 otherwise.

## Files

- `treescan.py`: CLI entry point.
- `scanner.py`: `scan(root)` generator, yields `(path, size)`; size
  limit is `scanner.SIZE_LIMIT_BYTES` (1,000,000 bytes).

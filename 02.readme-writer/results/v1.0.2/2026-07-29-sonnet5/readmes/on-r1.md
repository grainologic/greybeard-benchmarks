# treescan

Lists files larger than 1 MB under a directory tree, largest first.

## Usage

```
python treescan.py <directory>
```

Prints `size<TAB>path` per file, one per line, to stdout. A summary
(file count and total size) goes to stderr, so stdout stays pipeable:

```
$ python treescan.py . > big-files.txt
42 file(s) over 976.6 KB, 1.2 GB total
```

Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`,
and symlinks. Files that vanish or become unreadable mid-walk are
skipped rather than raising.

## Files

- `treescan.py`: CLI entry point, argument handling, output formatting.
- `scanner.py`: `scan(root)`, the directory walk. `SIZE_LIMIT_BYTES`
  (1,000,000) and `SKIP_DIRS` are set here.

## Exit codes

`0` on success, `2` on bad usage or a non-existent directory.

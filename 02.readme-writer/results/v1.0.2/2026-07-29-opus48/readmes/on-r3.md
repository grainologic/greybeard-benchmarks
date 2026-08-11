# treescan

List files larger than 1 MB under a directory tree, largest first.

## Usage

```
./treescan.py <directory>
```

Each line of stdout is a size and a path, tab-separated, sorted largest first:

```
4.2 MB	./logs/app.log
1.3 MB	./data/dump.csv
```

A summary (file count and total size) goes to stderr, so stdout stays pipeable:

```
./treescan.py . | head
```

Exit code is 2 for a missing argument, `-h`/`--help`, or a path that is not a directory.

## Behaviour

- The size threshold is 1,000,000 bytes (`SIZE_LIMIT_BYTES` in `scanner.py`).
- Symlinks are ignored.
- These directories are pruned: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- Files that vanish or become unreadable mid-walk are skipped.

## Files

- `treescan.py`: CLI, handling arguments, sorting, and formatting.
- `scanner.py`: the walk, threshold, and skip list.

Requires Python 3.6+ (f-strings). No dependencies.

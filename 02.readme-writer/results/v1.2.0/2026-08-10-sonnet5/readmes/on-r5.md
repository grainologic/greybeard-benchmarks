# treescan

List files larger than 1 MB under a directory tree.

## Usage

```
python treescan.py <directory>
```

Output is one line per file on stdout, size then path, largest first:

```
12.3 MB	./build/output.bin
1.1 MB	./assets/logo.png
2 file(s) over 976.6 KB, 13.4 MB total
```

The summary line goes to stderr, so the file list stays pipeable:

```
python treescan.py . 2>/dev/null | head
```

## Behavior

- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- Skips symlinks.
- Skips files that vanish or turn unreadable mid-walk.
- Size limit is fixed at 1,000,000 bytes (`scanner.SIZE_LIMIT_BYTES`).

## Files

- `treescan.py`: CLI entry point.
- `scanner.py`: the walk, importable on its own.

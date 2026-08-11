# treescan

Find the biggest files in a directory tree, fast.

`treescan` recursively walks a directory and lists every file over **1 MB**, sorted largest-first. Generated and vendored junk (`.git`, `node_modules`, `__pycache__`, etc.) is automatically skipped, so you only see real content.

## Quick start

```bash
# Scan the current directory
./treescan.py .

# Scan a specific path
./treescan.py ~/projects/large-repo

# Pipe the file list (summary goes to stderr, so the pipe stays clean)
./treescan.py . | head -20
```

## Example output

```
124.3 KB   ./src/assets/hero.png
88.2 KB    ./src/assets/logo.svg
15.7 KB    ./src/utils/helpers.py
14.1 KB    ./src/components/Editor.tsx

4 file(s) over 1.0 MB, 242.3 KB total
```

Results are printed to **stdout** (pipeable), the summary line is printed to **stderr**.

## How it works

- **`scanner.py`** — library that walks a directory tree with `os.walk`, prunes noise directories, ignores symlinks, and yields `(path, size)` tuples for every file over the size threshold.
- **`treescan.py`** — thin CLI wrapper that sorts results, formats sizes in human-readable units (B, KB, MB, GB), and prints the report.

### Skipped directories

| Directory        | Reason                          |
|------------------|---------------------------------|
| `.git`           | Git objects / history           |
| `.hg`, `.svn`    | Other VCS                       |
| `node_modules`   | npm dependencies                |
| `__pycache__`    | Python bytecode cache           |
| `.venv`          | Python virtual environment      |

### Ignored items

- **Symlinks** — never followed or reported.
- **Unreadable / vanished files** — silently skipped mid-walk.

## Configuration

Edit the constant at the top of `scanner.py` to change the size threshold:

```python
SIZE_LIMIT_BYTES = 1_000_000   # 1 MB (default)
SIZE_LIMIT_BYTES = 50_000_000  # 50 MB
```

To add directories to the skip list, edit `SKIP_DIRS` in the same file.

## Requirements

- Python 3.6+ (uses f-strings and `os.walk`; no third-party packages)

## License

MIT

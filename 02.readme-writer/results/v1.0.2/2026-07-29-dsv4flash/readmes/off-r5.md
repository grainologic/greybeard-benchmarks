# treescan — Find Large Files in a Directory Tree

**treescan** is a lightweight CLI tool that walks a directory tree and lists every file larger than a configurable size limit (default: 1 MB), sorted from largest to smallest. It skips common generated or vendored directories so scans stay fast and results stay relevant.

## Features

- **Size-sorted output** — largest files first, with human-readable sizes.
- **Smart pruning** — skips `.git`, `node_modules`, `__pycache__`, `.venv`, and other noisy directories.
- **Pipe-friendly** — file listing goes to stdout; a one-line summary goes to stderr.
- **Safe** — ignores symlinks, silently skips files that vanish or become unreadable mid-walk.

## Usage

```bash
python treescan.py <directory>
```

### Example

```bash
$ python treescan.py ~/projects

12.3 MB    /home/user/projects/data/dataset.csv
4.7 MB     /home/user/projects/logs/app.log
2.1 MB     /home/user/projects/assets/logo.png

3 file(s) over 1.0 MB, 19.1 MB total
```

## Output

- **stdout** — one line per large file in the format `<size>\t<path>`.
- **stderr** — a summary line showing the file count and total size of all matching files.

## Configuration

The size threshold is defined in `scanner.py`:

| Constant          | Default   | Description                                |
|-------------------|-----------|--------------------------------------------|
| `SIZE_LIMIT_BYTES` | `1_000_000` | Minimum file size (in bytes) to report.  |

### Skipped directories

These directories are automatically excluded from the walk:

- `.git`, `.hg`, `.svn` — version control internals.
- `node_modules` — vendored JavaScript dependencies.
- `__pycache__` — Python bytecode cache.
- `.venv` — Python virtual environments.

To add more, edit the `SKIP_DIRS` set in `scanner.py`.

## Project structure

```
├── scanner.py     # Library: directory walk + size filtering
├── treescan.py    # CLI entry point
└── README.md      # This file
```

- **`scanner.py`** — provides `scan(root)` generator that yields `(path, size)` tuples.
- **`treescan.py`** — parses command-line arguments, invokes `scanner.scan()`, sorts results, and prints them.

## Requirements

- Python 3.7+ (uses `os.walk` only, no third-party dependencies).

## License

MIT

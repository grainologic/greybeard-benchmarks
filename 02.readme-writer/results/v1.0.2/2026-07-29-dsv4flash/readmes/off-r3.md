# treescan

**treescan** finds the largest files in a directory tree. It scans for files over 1 MB, displays them sorted by size (largest first), and prints a summary — all while skipping the usual noise (`.git`, `node_modules`, etc.).

## Contents

- [Installation](#installation)
- [Usage](#usage)
- [Example](#example)
- [Configuration](#configuration)
- [How it works](#how-it-works)
- [License](#license)

## Installation

No pip install needed — just clone or copy the files and run `treescan.py` anywhere you have Python 3.6+.

```bash
git clone <repo-url>
cd treescan
chmod +x treescan.py          # optional
```

## Usage

```bash
./treescan.py <directory>
```

Results are written to **stdout** so you can pipe or redirect them. A one-line summary goes to **stderr** so it won't interfere with piping.

### Arguments

| Argument    | Description                         |
|-------------|-------------------------------------|
| `<directory>` | Root of the directory tree to scan |

### Exit codes

| Code | Meaning                    |
|------|----------------------------|
| `0`  | Scan completed successfully |
| `2`  | Invalid arguments or path   |

## Example

```bash
$ ./treescan.py ~/projects
152.4 MB    /home/user/projects/analytics/data/warehouse.db
 89.2 MB    /home/user/projects/analytics/data/export.ndjson
 12.7 MB    /home/user/projects/web/vendor/bundle.js
  4.2 MB    /home/user/projects/reports/q3-results.pdf
4 file(s) over 1.0 MB, 258.5 MB total
```

### Piping

Because output goes to **stdout** and summary to **stderr**, piping works cleanly:

```bash
$ ./treescan.py /var/log | cut -f2 | head -5
```

Only file paths reach the pipe; the summary line stays visible in the terminal.

## Configuration

The size threshold is set in **scanner.py**:

```python
SIZE_LIMIT_BYTES = 1_000_000   # 1 MB
```

Change this value directly — no config files or environment variables required.

### Skipped directories

The following directories are automatically pruned during the walk:

- `.git`, `.hg`, `.svn` — version control
- `node_modules` — JavaScript vendored dependencies
- `__pycache__` — Python bytecode caches
- `.venv` — virtual environments

Add or remove entries by editing the `SKIP_DIRS` set in `scanner.py`.

## How it works

The project is split into two files:

### scanner.py (library)

`scanner.scan(root)` uses `os.walk()` to traverse a directory tree. For each file it checks the size against `SIZE_LIMIT_BYTES` and yields matching `(path, size)` tuples. The walk prunes `SKIP_DIRS` in-place so those subtrees are never entered. Symlinks are silently ignored, and any file that disappears or becomes unreadable mid-walk is skipped instead of crashing.

### treescan.py (CLI)

A small entry point that parses the command-line argument, sorts results from `scanner.scan()` by size descending, formats each file size in human-readable units (B, KB, MB, GB), and prints the list. A summary line (count + total bytes) is sent to **stderr** to keep the file list pipe-friendly.

## License

MIT — see the [LICENSE](LICENSE) file for details.

*Note: a `LICENSE` file is not included by default. If you distribute or publish this tool, consider adding one (choose from [choosealicense.com](https://choosealicense.com)).*

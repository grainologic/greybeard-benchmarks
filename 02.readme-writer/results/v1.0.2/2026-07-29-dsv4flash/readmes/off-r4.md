# treescan

**treescan** is a small, focused utility that finds and lists files above a configurable size threshold (default: 1 MB) anywhere under a directory tree. Output is sorted largest-first and formatted in human-friendly units (B, KB, MB, GB), making it easy to spot disk-space hogs at a glance.

## Features

- **Fast by default** — prunes generated / vendored directories (`.git`, `node_modules`, `__pycache__`, `.venv`, etc.) before walking them.
- **Pipe-ready output** — file list goes to **stdout**; a one-line tally goes to **stderr**.
- **Human-readable sizes** — `12.4 MB` instead of `12978432`.
- **Safe** — silently skips symlinks and files that vanish or become unreadable mid-walk.

## Installation

No package manager needed. Just clone or download the two source files:

```bash
git clone <repo-url> treescan
cd treescan
chmod +x treescan.py
```

**Requirements:** Python ≥ 3.6 (uses only the standard library).

## Usage

```bash
./treescan.py <directory>
```

### Examples

List all files over 1 MB under the current directory:

```bash
./treescan.py .
```

Pipe the file list into another command (only the file paths and sizes go to stdout):

```bash
./treescan.py /var/log | head -10
```

### Output Format

```
23.4 MB     /home/user/projects/data/archive.zip
12.1 MB     /home/user/projects/node_modules/lodash/dist/lodash.min.js
1.0 MB      /home/user/projects/tests/fixtures/sample.bin
```

A summary line is written to stderr:

```
3 file(s) over 1.0 MB, 36.5 MB total
```

## Configuration

Edit the constant at the top of `scanner.py`:

| Constant           | Default     | Description                              |
|--------------------|-------------|------------------------------------------|
| `SIZE_LIMIT_BYTES` | `1_000_000` | Minimum file size (bytes) to report.     |
| `SKIP_DIRS`        | (see below) | Directory names that are never walked.   |

Default skipped directories:

```python
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Add or remove entries to match your project's conventions.

## Project Structure

```
├── README.md        ← this file
├── scanner.py       # library: directory walk & size filter
└── treescan.py      # CLI entry-point
```

### Module API

**`scanner.scan(root)`** — generator that yields `(path: str, size: int)` tuples for every file under `root` larger than `SIZE_LIMIT_BYTES`. The walk automatically prunes `SKIP_DIRS`.

```python
from scanner import scan

for path, size in scan("/some/dir"):
    print(path, size)
```

## License

MIT

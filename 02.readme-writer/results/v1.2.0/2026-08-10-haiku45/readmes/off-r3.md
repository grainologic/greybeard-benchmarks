# Treescan

A fast command-line tool to find and list large files in a directory tree.

## Overview

Treescan scans a directory tree and identifies all files exceeding a size limit (1 MB by default), outputting them sorted by size in descending order. It's useful for:

- Finding space hogs that could be cleaned up
- Discovering unexpectedly large files in a codebase
- Auditing repository contents before committing or deploying

## Features

- **Fast scanning** – Smartly skips vendor and generated directories (`.git`, `node_modules`, `__pycache__`, etc.)
- **Symlink safe** – Ignores symbolic links to avoid loops
- **Robust** – Gracefully handles files that disappear or become unreadable during the walk
- **Human-readable output** – Displays sizes in B, KB, MB, or GB
- **Sortable output** – Files listed largest first, one per line (tab-separated)
- **Pipeable** – Summary goes to stderr, file list to stdout for easy piping to other tools

## Installation

Ensure you have Python 3.6 or later installed. No external dependencies required.

```bash
git clone <repository>
cd treescan
```

## Usage

```bash
./treescan.py <directory>
```

### Example

```bash
$ ./treescan.py /path/to/project
150.5 MB    /path/to/project/data/archive.zip
75.2 MB     /path/to/project/build/output.bin
42.1 MB     /path/to/project/logs/2024.log
3 file(s) over 1.0 MB, 267.8 MB total
```

Output format:
- **Column 1**: File size (human-readable)
- **Column 2**: File path (absolute or relative)
- **Summary line** (stderr): Count of files, size limit threshold, and total size of large files

## Customization

To change the size threshold, edit the `SIZE_LIMIT_BYTES` constant in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 5_000_000  # 5 MB instead of 1 MB
```

To add or remove directories to skip, modify the `SKIP_DIRS` set:

```python
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "build", "dist"}
```

## API

You can also use `scanner.py` as a library in your own Python code:

```python
from scanner import scan

for path, size in scan("/path/to/directory"):
    print(f"{path}: {size} bytes")
```

The `scan()` generator yields tuples of `(path, size)` for each file exceeding the size limit, without any particular order.

## Exit Codes

- **0** – Success
- **2** – Usage error (invalid arguments or non-existent directory)

## License

See LICENSE file in the repository.

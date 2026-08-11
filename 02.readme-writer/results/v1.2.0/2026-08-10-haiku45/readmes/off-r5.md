# TreeScan

A fast Python utility to find large files in a directory tree.

## Overview

TreeScan recursively scans a directory and lists all files larger than a configurable size limit, sorted by size (largest first). It's useful for identifying disk space hogs, finding unexpectedly large files, or auditing project sizes.

## Features

- **Smart filtering**: Automatically skips common directories with generated or vendored content (`.git`, `node_modules`, `__pycache__`, `.venv`, etc.)
- **Symlink-safe**: Ignores symbolic links to avoid infinite loops and redundant scanning
- **Robust error handling**: Gracefully handles files that disappear or become unreadable during scanning
- **Human-readable output**: Displays file sizes in appropriate units (B, KB, MB, GB)
- **Pipeable**: Summary statistics go to stderr, file list goes to stdout (suitable for piping and further processing)

## Installation

No external dependencies required—uses only Python standard library.

```bash
git clone <repository>
cd treescan
```

## Usage

```bash
./treescan.py <directory>
```

### Examples

Find large files in the current directory:
```bash
./treescan.py .
```

Find large files in a project:
```bash
./treescan.py ~/my-project
```

Pipe results to other tools:
```bash
./treescan.py . | head -20  # Show top 20 largest files
./treescan.py . | grep ".iso"  # Filter for specific file types
```

### Output Format

Standard output shows one file per line:
```
<size>  <path>
```

Example:
```
250.5 MB	./videos/movie.mp4
125.3 MB	./backup/archive.tar.gz
45.2 MB	./node_modules/some-package/lib.so
```

Summary statistics are printed to stderr:
```
3 file(s) over 1.0 MB, 420.9 MB total
```

## Configuration

The default size limit is **1 MB** (1,000,000 bytes). To change this, edit the `SIZE_LIMIT_BYTES` constant in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000  # Change this value
```

Common values:
- `100_000` (100 KB)
- `1_000_000` (1 MB)
- `10_000_000` (10 MB)
- `100_000_000` (100 MB)

### Skipped Directories

The following directories are always skipped for performance:
- `.git`, `.hg`, `.svn` — Version control
- `node_modules` — Node.js dependencies
- `__pycache__` — Python cache
- `.venv` — Python virtual environments

To modify this list, edit `SKIP_DIRS` in `scanner.py`:

```python
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "your_dir"}
```

## API

### `scanner.scan(root)`

Generator function that yields `(path, size)` tuples for all files under `root` larger than `SIZE_LIMIT_BYTES`.

```python
from scanner import scan

for path, size in scan("/path/to/directory"):
    print(f"{path}: {size} bytes")
```

Features:
- Ignores symlinks
- Skips `SKIP_DIRS`
- Handles missing/unreadable files gracefully

## Performance

TreeScan is designed to be fast:
- Skips entire directory trees (`.git`, `node_modules`, etc.) to avoid scanning millions of generated files
- Single pass through the filesystem
- Minimal memory overhead

## Requirements

- Python 3.6+
- POSIX-like OS (Linux, macOS) or Windows

## License

See LICENSE file (if present) or contact the repository owner.

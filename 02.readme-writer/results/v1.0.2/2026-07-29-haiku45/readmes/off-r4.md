# treescan

A lightweight Python utility to find large files in a directory tree.

## Overview

`treescan` scans a directory and its subdirectories to identify all files larger than a specified size threshold (default: 1 MB). Results are displayed sorted by file size in descending order, making it easy to identify what's consuming disk space.

## Features

- **Fast scanning**: Intelligently skips common vendor and generated directories (`.git`, `node_modules`, `__pycache__`, `.venv`, etc.)
- **Robust**: Handles symlinks, permission errors, and files that disappear during the walk
- **Pipeable output**: File results go to stdout, summary stats go to stderr, keeping the output suitable for further processing
- **Human-readable sizes**: Automatically formats file sizes in B, KB, MB, or GB
- **Sorted results**: Files are displayed largest-first for quick analysis

## Installation

Simply download the Python files or clone the repository. Requires Python 3.6+.

```bash
git clone <repository-url>
cd treescan
```

## Usage

```bash
./treescan.py <directory>
```

### Examples

Scan the current directory:
```bash
./treescan.py .
```

Scan a specific directory:
```bash
./treescan.py /path/to/directory
```

Pipe output to other tools:
```bash
# Find largest files and save to a file
./treescan.py . > large_files.txt

# Count the number of large files
./treescan.py . | wc -l

# Extract just the file paths
./treescan.py . | awk '{print $2}'
```

## Output Format

Each file larger than the size limit is printed as:
```
<SIZE>    <PATH>
```

Example:
```
5.2 MB	./node_modules/package/dist/bundle.js
3.1 MB	./dist/app.wasm
2.8 MB	./data/archive.zip
```

A summary is printed to stderr:
```
3 file(s) over 1.0 MB, 11.1 MB total
```

## Configuration

To change the size limit, edit the `SIZE_LIMIT_BYTES` constant in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000  # Change this value (in bytes)
```

To skip additional directories, add them to the `SKIP_DIRS` set in `scanner.py`:

```python
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", ".mydir"}
```

## API

### `scanner.scan(root)`

Generator function that yields `(path, size)` tuples for all files under `root` larger than `SIZE_LIMIT_BYTES`.

```python
from scanner import scan

for path, size in scan('/path/to/directory'):
    print(f"{path}: {size} bytes")
```

## How It Works

1. Walks the directory tree starting from the given root
2. Prunes specified directories (`.git`, `node_modules`, etc.) to speed up traversal
3. Skips symlinks to avoid loops
4. Gracefully handles OSError exceptions (missing files, permission denied, etc.)
5. Yields all files exceeding the size threshold
6. Main script sorts results by size and formats them for display

## License

[Add your license here]

## Contributing

[Add contribution guidelines here]

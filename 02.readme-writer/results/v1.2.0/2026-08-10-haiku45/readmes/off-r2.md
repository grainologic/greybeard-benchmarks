# TreeScan

A command-line utility to find and list large files in a directory tree.

## Overview

TreeScan helps you identify large files that may be consuming disk space. It scans a directory tree and reports all files larger than 1MB, sorted by size (largest first), while intelligently skipping directories that typically contain generated or vendored content.

## Features

- **Fast scanning**: Skips common "unimportant" directories (`.git`, `node_modules`, `__pycache__`, etc.)
- **Robust**: Handles symlinks, vanishing files, and permission issues gracefully
- **Human-readable output**: File sizes displayed in B, KB, MB, or GB
- **Pipeable**: File list goes to stdout, summary to stderr
- **Sorted results**: Files listed largest first for easy spotting of space hogs

## Files

### `treescan.py`
The main command-line entry point. Run this script to scan a directory tree.

### `scanner.py`
Utility module providing the `scan()` function for finding large files. Can be imported and used in other Python scripts.

## Installation

No installation required. Ensure Python 3 is available on your system.

## Usage

### Basic usage

```bash
./treescan.py /path/to/directory
```

### Examples

Scan the current directory:
```bash
./treescan.py .
```

Scan your home directory:
```bash
./treescan.py ~
```

Scan and save results to a file:
```bash
./treescan.py . > large_files.txt
```

Piping to other tools:
```bash
./treescan.py . | grep ".log"
./treescan.py . | sort -rn
```

## Output Format

Each large file is printed on a single line with the format:

```
<SIZE>	<PATH>
```

For example:
```
45.3 MB	./node_modules/webpack/dist/webpack.js
23.1 MB	./build/output.iso
5.2 MB	./data/archive.zip
```

A summary is printed to stderr:
```
3 file(s) over 1.0 MB, 73.6 MB total
```

## Configuration

### Size Limit

The default size limit is **1 MB** (1,000,000 bytes). To change this, edit the `SIZE_LIMIT_BYTES` constant in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 5_000_000  # Change to 5 MB
```

### Skipped Directories

By default, these directories are skipped during scanning:
- `.git` - Git repositories
- `.hg` - Mercurial repositories
- `.svn` - Subversion repositories
- `node_modules` - Node.js dependencies
- `__pycache__` - Python cache
- `.venv` - Python virtual environments

To customize, edit the `SKIP_DIRS` set in `scanner.py`:

```python
SKIP_DIRS = {".git", "node_modules", "dist"}
```

## API Usage

You can import `scanner.py` into your own Python scripts:

```python
import scanner

# Find all large files
for path, size in scanner.scan("/path/to/directory"):
    print(f"{path}: {size} bytes")
```

## Exit Codes

- `0` - Success
- `2` - Usage error (invalid arguments or directory not found)

## Behavior

- **Symlinks**: Skipped (not followed)
- **Permission errors**: Silently skipped with graceful degradation
- **Vanishing files**: Handled gracefully if files are deleted during scan
- **Performance**: Optimized by pruning skip directories early in the walk

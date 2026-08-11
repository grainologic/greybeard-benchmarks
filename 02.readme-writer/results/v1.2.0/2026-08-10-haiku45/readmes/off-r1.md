# TreeScan

A lightweight Python utility to find and analyze large files in a directory tree.

## Overview

TreeScan scans a directory recursively and identifies all files larger than a configurable size limit (default: 1 MB). Files are reported sorted by size in descending order, making it easy to identify what's consuming disk space in your project.

Perfect for:
- Cleaning up bloated repositories
- Finding unexpectedly large files before committing
- Analyzing disk usage across project directories
- Identifying files that should be in `.gitignore`

## Features

- **Fast scanning**: Intelligent pruning of common unneeded directories (.git, node_modules, __pycache__, etc.)
- **Configurable size limit**: Edit `SIZE_LIMIT_BYTES` in `scanner.py` to adjust the threshold
- **Human-readable output**: File sizes displayed in B, KB, MB, or GB
- **Pipeable results**: File listing goes to stdout, summary to stderr for easy integration with other tools
- **Robust error handling**: Gracefully handles permissions issues, deleted files, and symlinks
- **Sorted output**: Files listed by size (largest first)

## Usage

```bash
python treescan.py <directory>
```

### Example

```bash
python treescan.py .
```

Output:
```
15.3 MB	./dist/bundle.js
8.2 MB	./data/dataset.csv
3.1 MB	./logs/archive.tar.gz
1.5 MB	./node_modules/some-package/index.js

3 file(s) over 1.0 MB, 28.1 MB total
```

## Output Format

- **stdout**: One line per large file: `<size> <path>` (tab-separated), sorted by size descending
- **stderr**: Summary line with count and total size of large files

The separation of output streams allows piping just the file list to other tools:

```bash
# Find and remove all large CSV files (if safe to do so)
python treescan.py . | grep '\.csv' | awk '{print $NF}' | xargs rm -i
```

## Files

- **`treescan.py`**: Main CLI entry point (executable)
- **`scanner.py`**: Core scanning logic; can be imported for use in other scripts

## Configuration

Edit `scanner.py` to adjust behavior:

```python
SIZE_LIMIT_BYTES = 1_000_000  # Change this threshold

SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}  # Add directories to skip
```

## Using as a Module

Import `scanner.py` in your own Python code:

```python
from scanner import scan, SIZE_LIMIT_BYTES

for path, size in scan("/path/to/directory"):
    print(f"{path}: {size} bytes")
```

## Requirements

- Python 3.x (no external dependencies)

## License

Open source. Feel free to modify and distribute.

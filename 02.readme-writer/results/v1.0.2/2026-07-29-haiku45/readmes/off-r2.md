# TreeScan

A fast, efficient Python utility to find large files in directory trees.

## Overview

TreeScan scans a directory and all its subdirectories to identify files larger than a specified size limit. It's useful for disk space analysis, finding unexpectedly large artifacts, and identifying files that shouldn't be committed to version control.

## Features

- **Fast scanning**: Efficiently walks directory trees with intelligent pruning
- **Smart defaults**: Automatically skips common directories containing generated/vendored code (`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`)
- **Human-readable output**: Shows file sizes in appropriate units (B, KB, MB, GB)
- **Safe operation**: Gracefully handles missing files, unreadable permissions, and symlinks
- **Sorted results**: Files displayed largest-first for quick identification
- **Pipeable output**: Summary goes to stderr, keeping stdout clean for piping to other tools

## Installation

Copy `treescan.py` and `scanner.py` to your project or add them to your PATH:

```bash
cp treescan.py scanner.py /usr/local/bin/
chmod +x /usr/local/bin/treescan.py
```

Or run directly with Python:

```bash
python3 treescan.py <directory>
```

## Usage

```bash
treescan.py <directory>
```

### Examples

Find all large files in the current directory:

```bash
treescan.py .
```

Find large files in a specific project:

```bash
treescan.py ~/my-project
```

Find large files and save results:

```bash
treescan.py . > large-files.txt 2> summary.txt
```

## Output Format

Each line contains a file larger than the size limit:

```
<SIZE>  <PATH>
```

Example output:

```
45.3 MB	./build/artifacts/app.dmg
12.7 MB	./node_modules/heavy-dependency/lib/data.bin
2.1 MB	./dist/bundle.js
```

A summary is printed to stderr (not shown in the example above):

```
3 file(s) over 1.0 MB, 60.1 MB total
```

## Configuration

### Size Limit

The default size limit is **1,000,000 bytes (1 MB)**. To change this, edit `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000  # Change this value
```

### Skip Directories

To customize which directories to skip, modify `SKIP_DIRS` in `scanner.py`:

```python
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

## API Usage

You can also use the scanner module in your own code:

```python
import scanner

# Scan a directory
for path, size in scanner.scan('.'):
    print(f"{path}: {size} bytes")
```

The `scanner.scan(root)` generator yields tuples of `(path, size)` for every file larger than `SIZE_LIMIT_BYTES`.

## Exit Codes

- **0**: Success
- **2**: Invalid arguments or directory not found

## Requirements

- Python 3.6+
- No external dependencies

## License

This tool is provided as-is.

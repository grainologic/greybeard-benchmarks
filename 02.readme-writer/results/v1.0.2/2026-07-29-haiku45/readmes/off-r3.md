# TreeScan

A lightweight Python utility for finding large files in a directory tree.

## Overview

TreeScan walks through a directory structure and identifies all files exceeding a specified size threshold. It's useful for:
- Discovering disk space hogs
- Identifying files that might need optimization or compression
- Analyzing directory structure and storage distribution
- Cleaning up unnecessary large files

## Features

- **Fast scanning** with automatic pruning of common non-essential directories
- **Sorted output** by file size (largest first)
- **Flexible size reporting** with human-readable units (B, KB, MB, GB)
- **Robust error handling** for symlinks, inaccessible files, and race conditions
- **Clean output** that's pipeable for further processing
- **Summary statistics** sent to stderr to preserve stdout for piping

## Usage

```bash
./treescan.py <directory>
```

### Example

```bash
./treescan.py /path/to/project
```

Output:
```
450.5 MB   /path/to/project/node_modules/some-package/bundle.min.js
125.3 MB   /path/to/project/dist/app.tar.gz
95.2 MB    /path/to/project/.git/objects/pack/objects.pack
...
3 file(s) over 1.0 MB, 671.0 MB total
```

## Configuration

The default size threshold is **1 MB** (`SIZE_LIMIT_BYTES = 1_000_000`). To change this, edit the constant in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 5_000_000  # 5 MB threshold
```

## Excluded Directories

The scanner automatically skips these directories to save time and avoid noise:

- `.git`, `.hg`, `.svn` — Version control
- `node_modules` — NPM dependencies
- `__pycache__` — Python bytecode
- `.venv` — Python virtual environments

To modify the exclusion list, edit the `SKIP_DIRS` set in `scanner.py`.

## Implementation Details

### `scanner.py`

Core scanning logic:
- `scan(root)` — Generator that yields `(path, size)` tuples for all files exceeding the size limit
- Automatically filters out symlinks
- Gracefully handles files that become inaccessible during the walk (e.g., deleted or permission changes)

### `treescan.py`

Command-line interface:
- Argument parsing and validation
- Size formatting with automatic unit conversion
- Sorted results output to stdout
- Summary statistics to stderr
- Exit codes: 0 (success), 2 (error)

## Exit Codes

- `0` — Success
- `2` — Invalid arguments or non-existent directory

## Piping Results

Since the summary is written to stderr, you can pipe the file list to other tools:

```bash
# Find .js files over 1 MB
./treescan.py /project | grep '\.js$'

# Export to a file
./treescan.py /project > large_files.txt

# Count large files
./treescan.py /project | wc -l
```

## Requirements

- Python 3.6+
- No external dependencies

## License

This project is provided as-is.

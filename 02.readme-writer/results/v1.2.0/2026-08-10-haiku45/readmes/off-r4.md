# TreeScan

A fast, practical utility to find large files in a directory tree.

## Overview

TreeScan scans a directory and reports all files larger than 1 MB, sorted by size in descending order. It's useful for identifying space hogs on your filesystem, understanding disk usage, and cleaning up bloated directories.

## Features

- **Fast scanning**: Intelligently skips common generated/vendored directories (`.git`, `node_modules`, `__pycache__`, etc.)
- **Symlink safe**: Ignores symlinks to avoid infinite loops
- **Robust**: Gracefully handles permission errors and files that disappear during scanning
- **Human-readable output**: Displays file sizes in B, KB, MB, or GB
- **Sorted results**: Lists files from largest to smallest
- **Summary statistics**: Prints count and total size of large files to stderr, keeping stdout pipeable

## Requirements

- Python 3.6+
- No external dependencies

## Usage

```bash
python3 treescan.py <directory>
```

### Example

```bash
python3 treescan.py /home/user
```

Output:
```
256.5 MB	/home/user/Videos/movie.mp4
145.3 MB	/home/user/Downloads/archive.zip
89.2 MB	/home/user/Pictures/backup.tar.gz
...
5 file(s) over 1.0 MB, 652.8 MB total
```

The summary line goes to stderr, so you can safely pipe the output:
```bash
python3 treescan.py /home/user | head -10
```

## Configuration

The size limit is hardcoded to 1 MB. To modify it, edit `SIZE_LIMIT_BYTES` in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000  # Change this value
```

To change which directories are skipped, modify `SKIP_DIRS` in `scanner.py`:

```python
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

## Architecture

- **treescan.py**: Main entry point; handles command-line arguments, formatting, and output
- **scanner.py**: Core scanning logic; yields (path, size) tuples for files exceeding the size limit

## Exit Codes

- `0`: Successful scan
- `2`: Invalid arguments or directory not found

## Performance

TreeScan is optimized for speed:
- Skips entire directories known to contain generated content
- Avoids stat calls on symlinks
- Uses single-pass directory walking
- Sorts results in memory only (suitable for most use cases)

For very large directory trees with millions of files, consider piping results to external tools for further processing.

## License

MIT

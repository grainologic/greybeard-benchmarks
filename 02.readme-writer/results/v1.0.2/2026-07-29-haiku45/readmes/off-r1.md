# treescan

A lightweight command-line utility to find large files in a directory tree.

## Overview

`treescan` scans a directory recursively and reports all files larger than a specified size limit (default: 1 MB), sorted by size from largest to smallest. This is useful for identifying disk space hogs, cleaning up unused files, or auditing project structure.

## Features

- **Fast scanning**: Intelligently skips common directories with generated or vendored content (`.git`, `node_modules`, `__pycache__`, etc.)
- **Robust**: Gracefully handles symlinks, vanishing files, and permission errors
- **Clean output**: File list goes to stdout (easily pipeable), summary goes to stderr
- **Human-readable sizes**: Displays file sizes in appropriate units (B, KB, MB, GB)
- **Sorted results**: Files listed from largest to smallest for quick identification of space consumers

## Usage

```bash
python treescan.py <directory>
```

### Example

```bash
python treescan.py /path/to/project
```

Output:
```
256.5 MB	/path/to/project/large-data.tar.gz
45.3 MB		/path/to/project/src/vendor/library.so
12.8 MB		/path/to/project/build/artifacts/binary
3 file(s) over 1.0 MB, 314.6 MB total
```

### Output Format

- **stdout**: One file per line with format `<size>\t<path>`, sorted by size (largest first)
- **stderr**: Summary line with file count, size limit, and total disk usage

## Configuration

Edit `scanner.py` to customize behavior:

- **`SIZE_LIMIT_BYTES`**: Change the file size threshold (default: `1_000_000` = 1 MB)
- **`SKIP_DIRS`**: Add or remove directories to skip during scanning (e.g., for project-specific build directories)

### Example: Custom Size Limit

```python
SIZE_LIMIT_BYTES = 5_000_000  # 5 MB threshold
```

### Example: Additional Skip Directories

```python
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "dist", "build"}
```

## Use Cases

- **Cleanup**: Identify large files to delete or archive
- **CI/CD**: Find unexpectedly large artifacts before committing
- **Auditing**: Understand disk usage patterns in large projects
- **Migration**: Prepare projects for storage constraints

## Implementation Details

### scanner.py

Core scanning module with:
- `scan(root)` function: Yields `(path, size)` tuples for files exceeding the size limit
- Symlink filtering
- Error handling for files that become inaccessible during scanning

### treescan.py

CLI entry point with:
- Directory validation
- Size formatting logic
- Output formatting and summary statistics

## Requirements

- Python 3.6+
- No external dependencies

## Error Handling

The tool handles common issues gracefully:
- **Invalid directory**: Reports error and exits with status 2
- **Inaccessible files**: Skips with no error
- **Vanishing files**: Continues scanning if files disappear during walk
- **Symlinks**: Skipped automatically to avoid loops and redundant scanning

## Exit Codes

- `0`: Success
- `2`: Invalid arguments or directory

## Tips

- **Pipe to tools**: Since file list goes to stdout, you can easily pipe to other commands:
  ```bash
  python treescan.py . | awk '{print $NF}' | xargs ls -lh
  ```

- **Save to file**: Redirect output while keeping summary on screen:
  ```bash
  python treescan.py /path > large_files.txt
  ```

- **Filter results**: Combine with grep or other tools:
  ```bash
  python treescan.py . 2>/dev/null | grep "\.log$"
  ```

## License

See repository for license information.

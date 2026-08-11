# TreeScan

A fast, efficient tool for finding large files in a directory tree.

## Description

TreeScan scans a directory tree and identifies all files larger than a configurable size limit. It's useful for:
- Discovering what's consuming disk space
- Identifying large dependencies or build artifacts
- Finding files that might be accidentally committed
- Storage auditing and cleanup

## Features

- **Fast scanning** with intelligent directory pruning
- **Smart skip list** - automatically ignores common generated directories (`.git`, `node_modules`, `__pycache__`, `.venv`, etc.)
- **Symlink safe** - ignores symbolic links to prevent infinite loops
- **Resilient** - gracefully handles permission errors and disappearing files
- **Clean output** - results sorted by file size, largest first
- **Formatted sizes** - human-readable output (B, KB, MB, GB)
- **Pipeable** - summary goes to stderr, file list to stdout for easy piping

## Requirements

- Python 3.6+
- No external dependencies

## Usage

```bash
./treescan.py <directory>
```

### Example

```bash
./treescan.py .
```

Output:
```
456.2 MB    ./node_modules/package/large-file.bin
123.5 MB    ./dist/build-artifact.iso
45.2 MB     ./data/archive.zip
3 file(s) over 1.0 MB, 624.9 MB total
```

- Large files are printed to stdout (one per line, with size and path)
- The summary line is printed to stderr

## Configuration

The size limit is defined by `SIZE_LIMIT_BYTES` in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000  # 1 MB
```

Modify this value to change the threshold for what's considered "large".

### Skipped Directories

The following directories are always skipped for faster scanning:
- `.git` - version control
- `.hg` - Mercurial
- `.svn` - Subversion
- `node_modules` - NPM/Node dependencies
- `__pycache__` - Python cache
- `.venv` - Python virtual environments

Customize the `SKIP_DIRS` set in `scanner.py` as needed.

## Files

- **`treescan.py`** - Command-line entry point; handles argument parsing, formatting, and output
- **`scanner.py`** - Core scanning module; yields (path, size) tuples for large files

## API

The `scanner` module can be imported and used programmatically:

```python
import scanner

for path, size in scanner.scan('/some/directory'):
    print(f"{path}: {size} bytes")
```

## Error Handling

TreeScan gracefully handles:
- Permission denied errors
- Files that disappear during the walk
- Symbolic links
- Invalid directory paths

## Exit Codes

- `0` - Success
- `2` - Usage error (invalid arguments or directory not found)

## Tips

- Pipe the output to other tools for further analysis:
  ```bash
  ./treescan.py . | grep node_modules
  ```

- Count files:
  ```bash
  ./treescan.py . | wc -l
  ```

- Get just the file paths:
  ```bash
  ./treescan.py . | cut -f2
  ```

- Redirect stdout to a file while keeping summary on console:
  ```bash
  ./treescan.py . > large-files.txt
  ```

## License

[Add your license here]

## Author

[Add author info here]

# treescan

`treescan` is a small, dependency-free Python utility that finds large files in a directory tree. It prints matching files from largest to smallest and writes a summary to standard error, so the file list can be piped into other commands.

## Features

- Recursively scans a directory
- Reports files larger than 1,000,000 bytes
- Sorts results by size, largest first
- Uses human-readable file sizes
- Ignores symbolic links
- Skips common generated, vendored, and metadata directories:
  - `.git`, `.hg`, `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`
- Continues when files disappear or become unreadable during a scan
- Requires only the Python standard library

## Requirements

Python 3.6 or newer.

## Usage

Run the command with the directory to scan:

```sh
python treescan.py <directory>
```

For example:

```sh
python treescan.py .
```

Example output:

```text
18.4 MB ./build/application.bin
3.2 MB  ./data/archive.dat
1.1 MB  ./assets/image.png
3 file(s) over 976.6 KB, 22.7 MB total
```

Each matching file is written to standard output as a human-readable size, a tab, and its path. The final summary is written to standard error. This keeps pipelines clean; for example, to save only the file list:

```sh
python treescan.py . > large-files.txt
```

To suppress the summary:

```sh
python treescan.py . 2>/dev/null
```

> The default threshold is exactly 1,000,000 bytes. Because displayed sizes use powers of 1024, the summary renders that threshold as `976.6 KB`. Files must be strictly larger than the threshold to be included.

## Configuration

The scan threshold and excluded directory names are defined in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Edit these constants to customize the tool. Directory exclusions are matched by name at any depth.

## Using the scanner as a module

The scanning logic can also be imported from Python:

```python
from scanner import scan

for path, size in scan("."):
    print(path, size)
```

`scan(root)` yields `(path, size)` tuples in filesystem traversal order. Sorting and formatting are handled by `treescan.py`.

## Exit status

- `0`: scan completed successfully
- `2`: missing or invalid arguments, help requested, or the supplied path is not a directory

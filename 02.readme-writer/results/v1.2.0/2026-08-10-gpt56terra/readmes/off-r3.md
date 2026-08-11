# TreeScan

TreeScan is a small, dependency-free Python command-line tool for finding files larger than **1,000,000 bytes** in a directory tree. It reports matching files from largest to smallest, making it useful for locating unexpectedly large files before sharing, archiving, or committing a project.

## Requirements

- Python 3

No packages need to be installed.

## Usage

Run the script with the directory to scan:

```sh
python3 treescan.py <directory>
```

For example, to scan the current directory:

```sh
python3 treescan.py .
```

Example output:

```text
2.4 MB	./artifacts/export.bin
1.1 MB	./data/records.json
```

The file list is written to standard output, one tab-separated `size` / `path` record per line. A summary is written to standard error, so the results can be piped without including the summary:

```sh
python3 treescan.py . > large-files.txt
```

```text
2 file(s) over 976.6 KB, 3.5 MB total
```

Files are sorted by size in descending order. Sizes use binary (1024-byte) units and are displayed as `B`, `KB`, `MB`, or `GB`.

## What is scanned

A file is reported only when its size is **strictly greater than 1,000,000 bytes**. The scanner:

- Recursively walks the supplied directory.
- Skips symbolic links.
- Ignores files that disappear or cannot be read while scanning.
- Prunes these directories: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv`.

## Errors

The command requires exactly one existing directory. Invalid input prints an error and usage information to standard error and exits with status code `2`.

```sh
python3 treescan.py --help
```

```text
usage: treescan.py <directory>
```

## Programmatic use

The scanning logic is also available from `scanner.py`:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan(root)` yields `(path, size_in_bytes)` tuples for matching files. The threshold is exposed as `scanner.SIZE_LIMIT_BYTES`.

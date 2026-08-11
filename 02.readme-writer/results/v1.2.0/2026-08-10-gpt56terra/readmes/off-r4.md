# TreeScan

TreeScan is a small, dependency-free Python utility for finding files larger than **1,000,000 bytes** (approximately 1 MB) in a directory tree. It prints matching files from largest to smallest, making it useful for locating unexpectedly large files before committing, archiving, or cleaning a project.

## Requirements

- Python 3
- No third-party packages

## Usage

Run the command with the directory to scan:

```sh
python3 treescan.py <directory>
```

For example, to scan the current directory:

```sh
python3 treescan.py .
```

File results are written to standard output, one per line:

```text
2.4 MB	./assets/archive.zip
1.1 MB	./data/export.json
```

A summary is written to standard error so that the results can be piped or redirected without including it:

```text
2 file(s) over 976.6 KB, 3.5 MB total
```

For example, save just the file list:

```sh
python3 treescan.py . > large-files.txt
```

> The displayed threshold is formatted as `976.6 KB`, but the actual threshold is exactly 1,000,000 bytes. Files must be strictly larger than that value to be reported.

## Behavior

- Recursively scans the supplied directory.
- Lists matching files in descending order by size.
- Ignores symbolic links.
- Skips files that disappear or cannot be read while the scan is running.
- Does not descend into generated, metadata, or vendored directories:
  - `.git`, `.hg`, `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`

If the argument is missing, help is requested, or the path is not a directory, TreeScan prints a usage or error message to standard error and exits with status `2`.

## Python API

The scanning logic can also be imported from `scanner.py`:

```python
import scanner

for path, size_in_bytes in scanner.scan("."):
    print(path, size_in_bytes)
```

`scanner.scan(root)` yields `(path, size)` tuples for files over `scanner.SIZE_LIMIT_BYTES` (`1_000_000`).

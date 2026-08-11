# treescan

List files larger than 1,000,000 bytes in a directory tree.

`treescan.py` prints matching files to standard output, sorted largest first. Each line contains a human-readable size and the file path. A summary is printed to standard error, so the file list can be piped to another command.

## Requirements

- Python 3.6 or newer

The tool uses only the Python standard library.

## Usage

```text
python treescan.py <directory>
```

Scan the current directory:

```sh
python treescan.py .
```

Save only the file list while leaving the summary on the terminal:

```sh
python treescan.py . > large-files.txt
```

The file list goes to stdout. The summary goes to stderr.

## What it scans

- Files larger than 1,000,000 bytes. Files at exactly the limit are excluded.
- Directories recursively under the supplied directory.
- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` are skipped.
- Symlinks are skipped.
- Files that disappear or become unreadable during the scan are skipped.

The size threshold is defined by `scanner.SIZE_LIMIT_BYTES`.

## Exit status

- `0`: scan completed.
- `2`: the argument count is wrong, help was requested, or the path is not a directory.

## Python API

`scanner.scan(root)` yields `(path, size)` pairs for matching files:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

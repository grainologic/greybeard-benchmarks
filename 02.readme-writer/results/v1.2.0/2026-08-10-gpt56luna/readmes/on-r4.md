# treescan

`treescan.py` finds files larger than 1,000,000 bytes under a directory.

It prints matching files from largest to smallest. Each output line contains a human-readable size, a tab, and the file path. The summary goes to stderr, so stdout can be piped to another command.

## Requirements

- Python 3
- No third-party packages

## Usage

```text
python treescan.py <directory>
```

Example:

```text
$ python treescan.py .
2.0 MB\t.\src\large.bin
1 file(s) over 976.6 KB, 2.0 MB total
```

The file list is written to stdout. The summary is written to stderr:

```sh
python treescan.py . > large-files.txt
```

Use `-h` or `--help` to print the usage line.

## Scan rules

- Files must be larger than 1,000,000 bytes. A file exactly at the limit is excluded.
- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories are skipped.
- Symlinks are skipped.
- Files that disappear or become unreadable while scanning are skipped.
- Results are sorted by size in descending order.

## Exit status

- `0`: scan completed
- `2`: help request or missing or invalid directory argument

## Library use

`scanner.py` exposes the scan operation for Python callers:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

The threshold is available as `scanner.SIZE_LIMIT_BYTES`. The skipped directory names are in `scanner.SKIP_DIRS`.

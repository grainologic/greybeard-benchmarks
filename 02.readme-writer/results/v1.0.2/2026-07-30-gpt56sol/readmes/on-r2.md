# TreeScan

TreeScan finds large files in a directory tree. It prints matching files from largest to smallest, with a summary on standard error.

## Requirements

- Python 3
- No third-party packages

## Usage

Run the script from this directory:

```console
$ python treescan.py <directory>
```

On systems that honor the script's shebang, it can also run directly:

```console
$ ./treescan.py <directory>
```

Example:

```console
$ python treescan.py ./data
4.2 GB  ./data/archive.tar
18.7 MB ./data/logs/server.log
2 file(s) over 976.6 KB, 4.2 GB total
```

Each file record is written to standard output as a human-readable size, a tab, and the path. The summary is written to standard error, so pipelines receive only file records:

```console
$ python treescan.py ./data > large-files.txt
2 file(s) over 976.6 KB, 4.2 GB total
```

The fixed threshold is 1,000,000 bytes. Change `SIZE_LIMIT_BYTES` in `scanner.py` to use another threshold.

## Scan behavior

TreeScan:

- ignores files at or below the threshold
- skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories
- ignores symbolic links
- continues when a file disappears or becomes unreadable during the scan

A valid directory returns exit status `0`. Missing arguments, extra arguments, help flags, and invalid directories return `2` with a message on standard error.

## Python API

`scanner.scan(root)` yields `(path, size)` pairs for matching files. Results from this generator follow filesystem traversal order; sorting is applied by `treescan.py`.

```python
import scanner

for path, size in scanner.scan("./data"):
    print(size, path)
```

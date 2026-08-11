# treescan

`treescan` lists files larger than 1,000,000 bytes under a directory. Results are sorted largest first. The file list goes to stdout and the summary goes to stderr, so stdout can be piped to another command.

## Requirements

Python 3. No third-party packages are required.

## Usage

```console
$ python treescan.py <directory>
```

Example:

```console
$ python treescan.py demo-data
1.9 MB	demo-data\sub\two.bin
976.6 KB	demo-data\sub\one.bin
2 file(s) over 976.6 KB, 2.9 MB total
```

The spacing between each size and path is a tab. The final line is written to stderr.

Files exactly 1,000,000 bytes are excluded. The scan skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories.

An invalid directory or invalid argument count prints usage information or an error to stderr and exits with status 2. A completed scan exits with status 0.

## Python API

`scanner.scan()` yields `(path, size)` pairs. It does not sort them.

```python
from scanner import scan

for path, size in scan("."):
    print(size, path)
```

Change `scanner.SIZE_LIMIT_BYTES` before calling `scan()` to use another limit.

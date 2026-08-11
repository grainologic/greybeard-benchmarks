# TreeScan

TreeScan is a small, dependency-free command-line tool for finding large files in a directory tree. It prints matching files from largest to smallest and writes a summary to standard error, leaving the file list easy to pipe into other commands.

By default, a large file is any file **greater than 1,000,000 bytes**.

## Requirements

- Python 3
- No third-party packages

## Usage

```text
python treescan.py <directory>
```

On Unix-like systems, the executable can also be run directly:

```bash
./treescan.py <directory>
```

For example:

```bash
python treescan.py ./data
```

Example output:

```text
18.4 MB	./data/archive.zip
2.1 MB	./data/video.mp4
```

A summary is written to standard error:

```text
2 file(s) over 976.6 KB, 20.5 MB total
```

Sizes are displayed using 1024-byte units. The default 1,000,000-byte threshold therefore appears as `976.6 KB` in the summary.

### Piping and redirection

Only the file list is written to standard output:

```bash
python treescan.py ./data > large-files.txt
python treescan.py ./data | grep '\.zip$'
```

To capture the summary as well, redirect standard error:

```bash
python treescan.py ./data > large-files.txt 2> summary.txt
```

## Scan behavior

TreeScan:

- recursively walks the requested directory;
- sorts matches by size, largest first;
- ignores symbolic links;
- skips files that become unavailable or unreadable during the scan; and
- prunes common generated, vendored, and metadata directories:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`

Directory names in this list are skipped wherever they occur in the tree.

## Changing the size limit

The threshold is defined in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
```

Change this value to use a different limit. A file must be strictly larger than the configured value to be included.

## Python API

The scanner can also be used from Python:

```python
from scanner import scan

for path, size in scan("./data"):
    print(path, size)
```

`scan(root)` yields `(path, size)` tuples in traversal order. Sorting and human-readable size formatting are handled by the command-line interface in `treescan.py`.

## Exit status

- `0`: scan completed successfully
- `2`: missing/invalid arguments, help requested, or the supplied path is not a directory

Run without arguments to see the usage message:

```bash
python treescan.py
```

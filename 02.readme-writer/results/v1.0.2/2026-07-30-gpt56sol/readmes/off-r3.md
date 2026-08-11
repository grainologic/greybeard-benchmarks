# TreeScan

TreeScan is a small, dependency-free command-line tool for finding large files in a directory tree. It prints matching files from largest to smallest and writes a summary to standard error, so the file list can be redirected or piped independently.

By default, a large file is one whose size is **greater than 1,000,000 bytes**.

## Requirements

- Python 3
- No third-party packages

## Usage

Run TreeScan from this directory and pass the directory to inspect:

```sh
python treescan.py <directory>
```

On systems where the script is executable, it can also be run directly:

```sh
./treescan.py <directory>
```

Example:

```sh
python treescan.py ~/projects
```

Standard output contains one matching file per line, with the human-readable size followed by the path:

```text
24.8 MB /home/user/projects/archive.bin
3.2 MB  /home/user/projects/data/export.csv
```

(The separator between the size and path is a tab.) The summary is sent to standard error:

```text
2 file(s) over 976.6 KB, 28.0 MB total
```

This makes the results easy to pipe or save without including the summary:

```sh
python treescan.py ~/projects > large-files.txt
```

## Scan behavior

TreeScan:

- recursively scans the requested directory;
- sorts results by size, largest first;
- ignores symbolic links;
- skips files that become unavailable or unreadable during the scan; and
- does not descend into common generated, metadata, or vendored directories:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`

Directory names are matched exactly and are skipped wherever they occur in the tree.

## Changing the size limit

There is currently no command-line option for the threshold. To change it, edit `SIZE_LIMIT_BYTES` in [`scanner.py`](scanner.py):

```python
SIZE_LIMIT_BYTES = 1_000_000
```

Only files strictly larger than this value are reported. Displayed sizes are formatted using 1024-byte units.

## Using the scanner as a module

The scanning logic can be imported separately:

```python
from scanner import scan

for path, size in scan("/path/to/directory"):
    print(path, size)
```

`scan(root)` yields `(path, size)` tuples in traversal order. Sorting and output formatting are handled by `treescan.py`.

## Exit status

- `0` — the scan completed successfully, including when no files matched.
- `2` — arguments were invalid or the supplied path was not a directory.

Show the usage message with:

```sh
python treescan.py --help
```

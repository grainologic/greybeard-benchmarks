# TreeScan

TreeScan is a small, dependency-free command-line tool for finding large files in a directory tree. It reports every file larger than **1,000,000 bytes**, ordered from largest to smallest.

Generated and vendored directories are skipped automatically, making TreeScan useful for quickly spotting unexpectedly large files in a project without scanning directories such as `.git` or `node_modules`.

## Requirements

- Python 3
- No third-party packages

## Usage

Run TreeScan with the directory you want to inspect:

```sh
python treescan.py <directory>
```

For example:

```sh
python treescan.py .
python treescan.py /path/to/project
```

On Unix-like systems, you can also make use of the executable shebang:

```sh
./treescan.py /path/to/project
```

## Output

Matching files are written to standard output, one per line, with the human-readable size followed by the path:

```text
18.4 MB	./build/application.bin
2.1 MB	./assets/banner.png
```

Results are sorted by size in descending order. A summary is written to standard error:

```text
2 file(s) over 976.6 KB, 20.5 MB total
```

Because the summary uses standard error, the file list can be piped or redirected independently:

```sh
python treescan.py . > large-files.txt
python treescan.py . | grep '\.zip$'
```

> The scan threshold is defined as 1,000,000 bytes. Sizes in the output are formatted using 1,024-byte units, so the threshold appears in the summary as `976.6 KB`.

## Scan behavior

TreeScan:

- reports regular files strictly larger than 1,000,000 bytes;
- ignores symbolic links;
- skips files that disappear or become unreadable during the scan;
- does not descend into these directories:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`

## Configuration

The size threshold and excluded directory names are constants in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Edit these values if you need a different threshold or exclusion list.

## Python API

The scanner can also be used from Python:

```python
import scanner

for path, size in scanner.scan("/path/to/project"):
    print(path, size)
```

`scanner.scan(root)` yields `(path, size)` tuples in filesystem traversal order. Sorting and display formatting are handled by `treescan.py`.

## Exit status

- `0` — the scan completed successfully, including when no matching files were found;
- `2` — usage was invalid or the supplied path was not a directory.

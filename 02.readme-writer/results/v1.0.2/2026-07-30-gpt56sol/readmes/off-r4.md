# TreeScan

TreeScan is a small, dependency-free command-line tool that finds large files in a directory tree. It prints matching files from largest to smallest and writes a summary to standard error, so the file list can be redirected or piped independently.

By default, a large file is one whose size is **greater than 1,000,000 bytes**.

## Requirements

- Python 3
- No third-party packages

## Usage

Run the script with the directory to scan:

```sh
python treescan.py <directory>
```

On Unix-like systems, the executable can also be invoked directly:

```sh
./treescan.py <directory>
```

Example:

```console
$ python treescan.py ./build
8.4 MB  ./build/archive.zip
2.1 MB  ./build/app.bundle.js
2 file(s) over 976.6 KB, 10.5 MB total
```

Each result contains a human-readable size, a tab, and the file path. Results are written to standard output; the final summary is written to standard error.

This makes it easy to process only the matching paths:

```sh
python treescan.py . 2>/dev/null
```

If the argument is missing, more than one argument is supplied, or the path is not a directory, TreeScan prints an error or usage message and exits with status `2`.

## Scan behavior

TreeScan:

- walks the target directory recursively;
- reports only files strictly larger than the configured limit;
- sorts results by size, largest first;
- does not follow or report symbolic links;
- skips files that disappear or become unreadable during the scan; and
- prunes common generated, vendored, and metadata directories:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`

## Changing the size limit

The threshold is defined in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
```

Change this value to use a different limit. For example, to report files larger than 10 MiB:

```python
SIZE_LIMIT_BYTES = 10 * 1024 * 1024
```

## Using the scanner as a module

The scanning logic can also be imported from Python:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan()` yields `(path, size)` tuples in traversal order. Sorting and output formatting are handled by `treescan.py`.

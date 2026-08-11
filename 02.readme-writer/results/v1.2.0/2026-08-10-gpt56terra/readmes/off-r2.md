# TreeScan

TreeScan is a small, dependency-free Python command-line tool for finding files larger than 1,000,000 bytes in a directory tree. It prints matching files from largest to smallest and writes a summary to standard error, so the file list remains easy to pipe into other commands.

## Requirements

- Python 3
- No third-party packages

## Usage

Run the script with the directory to scan:

```sh
python treescan.py <directory>
```

For example, to scan the current directory:

```sh
python treescan.py .
```

Example output:

```text
2.4 MB	./build/archive.zip
1.2 MB	./data/export.csv
```

The summary is sent to standard error:

```text
2 file(s) over 976.6 KB, 3.6 MB total
```

To save or further process only the file list, redirect standard output as usual:

```sh
python treescan.py . > large-files.txt
```

To include the summary in the same output, redirect standard error as well:

```sh
python treescan.py . > scan-results.txt 2>&1
```

## Behavior

- Reports files whose size is **strictly greater than 1,000,000 bytes**.
- Sorts results by size, largest first.
- Displays sizes using binary 1024-based units (`KB`, `MB`, and `GB`).
- Recurses through the supplied directory.
- Does not follow or report symbolic links.
- Skips directories commonly containing generated or vendored content:
  - `.git`, `.hg`, `.svn`
  - `node_modules`, `__pycache__`, `.venv`
- Ignores files that disappear or cannot be read while the scan is running.

## Exit codes

- `0` — scan completed.
- `2` — the directory argument was missing or invalid. Help (`-h` or `--help`) also prints usage and exits with `2`.

## Project files

- `treescan.py` — command-line interface and output formatting.
- `scanner.py` — recursive scan implementation and configuration.

## Changing the size limit

Edit `SIZE_LIMIT_BYTES` near the top of [`scanner.py`](scanner.py):

```python
SIZE_LIMIT_BYTES = 1_000_000
```

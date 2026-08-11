# TreeScan

TreeScan is a small, dependency-free command-line tool for finding large files in a directory tree. It recursively scans a directory, lists files larger than **1,000,000 bytes**, and sorts them from largest to smallest.

Generated and vendored directories are skipped, as are symbolic links. A summary is written separately to standard error, so the file list can be redirected or piped to another command.

## Requirements

- Python 3.6 or later
- No third-party packages

## Usage

Run TreeScan with the directory you want to inspect:

```sh
python treescan.py <directory>
```

On Unix-like systems, the script can also be run directly if it is executable:

```sh
./treescan.py <directory>
```

For example:

```console
$ python treescan.py ./project
12.4 MB	./project/assets/video.mp4
2.1 MB	./project/data/archive.zip
2 file(s) over 976.6 KB, 14.5 MB total
```

Each matching file is printed to **stdout** as a human-readable size, a tab, and its path. Results are ordered largest first. The final summary is printed to **stderr**.

This separation makes the output easy to process:

```sh
# Save only the file list
python treescan.py ./project > large-files.txt

# Suppress the summary
python treescan.py ./project 2>/dev/null

# Search the results
python treescan.py ./project | grep '\.zip$'
```

> The configured threshold is 1,000,000 decimal bytes. Sizes are displayed using 1,024-byte units, so the threshold appears as `976.6 KB` in the summary.

## Scan behavior

TreeScan:

- scans subdirectories recursively;
- reports only files **strictly larger than** 1,000,000 bytes;
- ignores symbolic links;
- skips files that become unavailable or unreadable during the scan; and
- does not descend into these directories:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`

Paths are displayed in the format used by the operating system.

## Exit status

| Status | Meaning |
| --- | --- |
| `0` | The scan completed, including when no large files were found. |
| `2` | The arguments were invalid or the supplied path was not a directory. |

Show the usage message with:

```sh
python treescan.py --help
```

## Configuration

The size threshold and skipped directory names are defined at the top of `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Edit these values to change the default behavior.

## Python API

The scanner can also be used from Python. `scanner.scan()` yields `(path, size_in_bytes)` tuples in filesystem traversal order:

```python
import scanner

for path, size in scanner.scan("./project"):
    print(path, size)
```

Sorting and human-readable formatting are handled by the command-line script rather than by `scanner.scan()`.

## Project layout

- `treescan.py` — command-line interface, sorting, formatting, and summary output
- `scanner.py` — recursive file scanner and configuration

# TreeScan

TreeScan is a small, dependency-free command-line tool for finding large files in a directory tree. It prints matching files from largest to smallest and writes a summary to standard error, so the file list can be piped to other commands.

By default, a large file is any file **larger than 1,000,000 bytes**.

## Features

- Recursively scans a directory
- Sorts results by size, largest first
- Displays human-readable file sizes
- Keeps summary output separate from the pipeable file list
- Skips symlinks and files that become unavailable during a scan
- Prunes common generated, vendored, and metadata directories:
  - `.git`, `.hg`, `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`

## Requirements

- Python 3
- No third-party packages

## Usage

Run TreeScan with the directory to inspect:

```sh
python treescan.py <directory>
```

For example:

```sh
python treescan.py .
```

Example output:

```text
18.4 MB	./build/archive.bin
2.1 MB	./assets/video.mp4
```

A summary is written to standard error:

```text
2 file(s) over 976.6 KB, 20.5 MB total
```

The threshold is 1,000,000 bytes; sizes shown in the output are formatted using units based on 1024 bytes.

On Unix-like systems, `treescan.py` can also be made executable and run directly:

```sh
chmod +x treescan.py
./treescan.py .
```

### Pipe or redirect results

Because only the file list is written to standard output, it can be redirected without including the summary:

```sh
python treescan.py . > large-files.txt
```

To suppress the summary:

```sh
python treescan.py . 2>/dev/null
```

To capture both streams separately:

```sh
python treescan.py . > large-files.txt 2> summary.txt
```

## Configuration

The scan settings are defined near the top of `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Change `SIZE_LIMIT_BYTES` to use a different threshold, or edit `SKIP_DIRS` to control which directory names are pruned.

Files exactly equal to the threshold are not reported; a file must be larger than it.

## Python API

The scanner can also be used from Python:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan(root)` yields `(path, size)` tuples in traversal order. Sorting and output formatting are handled by `treescan.py`.

## Exit status

- `0` — scan completed
- `2` — missing/invalid arguments, help requested, or the supplied path is not a directory

Display the usage message with:

```sh
python treescan.py --help
```

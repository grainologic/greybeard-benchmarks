# Treescan

Treescan is a small, dependency-free command-line tool for finding large files in a directory tree. It prints matching files from largest to smallest and writes a summary to standard error, keeping the file list easy to pipe into other commands.

By default, Treescan reports files larger than **1,000,000 bytes**.

## Features

- Recursively scans a directory
- Sorts results by size, largest first
- Displays human-readable file sizes
- Keeps normal output and the summary on separate streams
- Skips symlinks
- Ignores common generated, vendored, and metadata directories:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`
- Continues when files disappear or become unreadable during a scan
- Uses only the Python standard library

## Requirements

- Python 3.6 or later

## Usage

Run Treescan with the directory to inspect:

```sh
python treescan.py <directory>
```

For example:

```sh
python treescan.py .
```

Example output:

```text
12.4 MB ./build/application.bin
3.1 MB  ./data/archive.dat
```

The summary is written to standard error:

```text
2 file(s) over 976.6 KB, 15.5 MB total
```

> The configured threshold is 1,000,000 bytes. Displayed sizes are divided by 1024, so the threshold appears as 976.6 KB in the summary.

On Unix-like systems, you can also make the script executable:

```sh
chmod +x treescan.py
./treescan.py .
```

## Piping and redirection

Because matching files go to standard output and the summary goes to standard error, you can process or save the file list independently:

```sh
python treescan.py . > large-files.txt
```

Hide the summary:

```sh
python treescan.py . 2>/dev/null
```

Sort order is already largest first. Each output line contains a formatted size and path separated by a tab.

## Configuration

The scan settings are defined near the top of `scanner.py`.

Change the size threshold:

```python
SIZE_LIMIT_BYTES = 1_000_000
```

Change the directories that are pruned during traversal:

```python
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

The threshold comparison is strict: a file must be larger than `SIZE_LIMIT_BYTES`, not equal to it.

## Python API

The scanner can also be used from Python:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan(root)` is a generator yielding `(path, size)` tuples. Results from the generator are in filesystem traversal order; sorting is performed by the command-line interface in `treescan.py`.

## Exit codes

- `0` — scan completed successfully
- `2` — missing or invalid arguments, help requested, or the supplied path is not a directory

# treescan

`treescan.py` lists files larger than 1,000,000 bytes under a directory. Results are sorted largest first. The file list goes to stdout, so it can be piped. A count and total go to stderr.

## Requirements

- Python 3

The tool uses only the Python standard library.

## Usage

```sh
python3 treescan.py <directory>
```

Example:

```sh
python3 treescan.py .
```

Output looks like this:

```text
12.4 MB	./build/archive.zip
1.1 MB	./data/export.csv
2 file(s) over 976.6 KB, 13.5 MB total
```

The first two lines are written to stdout. The summary is written to stderr. Sizes use 1024-based units for display. A file is included only when its size is strictly greater than 1,000,000 bytes.

## Scan rules

The scanner:

- skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories;
- ignores symbolic links;
- skips files that disappear or become unreadable during the scan;
- reports regular files and other filesystem entries that `os.path.getsize()` can read.

Skipped directory names apply at any depth in the tree.

## Exit codes

- `0`: scan completed;
- `2`: the argument is missing, extra, `-h`, `--help`, or is not a directory.

## Files

- `treescan.py`: command-line interface and output formatting.
- `scanner.py`: directory traversal and size filtering.

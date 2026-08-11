# TreeScan

TreeScan lists files larger than 1,000,000 bytes in a directory tree. Results are sorted from largest to smallest and written to stdout. A count and combined size are written to stderr, so the file list can be redirected or piped on its own.

## Requirements

- Python 3
- No third-party packages

Keep `treescan.py` and `scanner.py` in the same directory.

## Usage

```console
python treescan.py <directory>
```

Example:

```console
$ python treescan.py readme-example
1.9 MB readme-example\database.dump
976.6 KB readme-example\archive.zip
2 file(s) over 976.6 KB, 2.9 MB total
```

The file rows are tab-separated. Path separators follow the operating system. The summary may appear before or after the rows when stdout and stderr share a terminal.

To save only the file list:

```console
python treescan.py . > large-files.txt
```

## Scan rules

TreeScan:

- includes files only when their size is greater than 1,000,000 bytes;
- skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories;
- ignores symbolic links; and
- continues when a file disappears or becomes unreadable during the scan.

Sizes are displayed in binary multiples of 1,024, using the labels `KB`, `MB`, and `GB`.

To change the threshold, edit `SIZE_LIMIT_BYTES` in `scanner.py`.

## Exit status

- `0`: the scan completed, including when no matching files were found.
- `2`: the argument was missing, help was requested, or the path was not a directory.

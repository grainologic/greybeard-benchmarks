# TreeScan

TreeScan lists files larger than 1,000,000 bytes in a directory tree. Results are sorted from largest to smallest.

## Requirements

Python 3.6 or later. TreeScan uses only the Python standard library.

## Usage

```text
python treescan.py <directory>
```

On systems where `treescan.py` is executable:

```text
./treescan.py <directory>
```

Example:

```console
$ python treescan.py ./build
18.4 MB ./build/archive.tar
2.1 MB  ./build/app.bundle.js
2 file(s) over 976.6 KB, 20.5 MB total
```

Each result contains a human-readable size, a tab, and the file path. Results go to standard output. The summary goes to standard error, so results can be redirected or piped separately:

```text
python treescan.py ./build > large-files.txt
```

## Scan behavior

- Reports files strictly larger than 1,000,000 bytes.
- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories.
- Ignores symbolic links.
- Skips files that become unavailable or unreadable during the scan.

Sizes are displayed in binary multiples of 1,024, using the labels `KB`, `MB`, and `GB`. The scanner collects matching files before printing them so it can sort them by size.

To change the threshold or skipped directory names, edit `SIZE_LIMIT_BYTES` or `SKIP_DIRS` in `scanner.py`.

## Exit status

- `0`: the scan completed
- `2`: the arguments are invalid, help was requested, or the path is not a directory

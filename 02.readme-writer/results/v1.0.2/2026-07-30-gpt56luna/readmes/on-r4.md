# treescan

`treescan` lists files larger than 1,000,000 bytes in a directory tree. Results are sorted largest first. The file list goes to stdout, and a summary goes to stderr, so the list can be piped to another command.

## Requirements

- Python 3

The tool uses only the Python standard library.

## Usage

```console
python treescan.py <directory>
```

Example:

```console
python treescan.py .
```

Example output:

```text
12.4 MB\t./data/archive.bin
1.1 MB\t./build/report.dat
```

The summary is printed separately on stderr:

```text
2 file(s) over 976.6 KB, 13.5 MB total
```

To capture only the file list:

```console
python treescan.py . > large-files.txt
```

## Scan rules

- Files must be larger than 1,000,000 bytes. A file exactly 1,000,000 bytes is not reported.
- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories are skipped.
- Symlinked files are skipped.
- Files that disappear or become unreadable during the scan are skipped.
- Sizes are formatted using binary units: 1 KB is 1,024 bytes.

The size limit and skipped directory names are defined in `scanner.py`.

## Exit status

- `0`: scan completed
- `2`: invalid arguments or the path is not a directory

## Python API

`scanner.scan(root)` yields `(path, size)` pairs for matching files:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

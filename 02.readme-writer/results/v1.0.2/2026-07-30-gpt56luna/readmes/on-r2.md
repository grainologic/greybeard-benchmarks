# treescan

`treescan.py` lists files larger than 1,000,000 bytes under a directory. Results are sorted from largest to smallest.

## Requirements

- Python 3.6 or newer
- No third-party packages

## Usage

```text
python treescan.py <directory>
```

Example:

```console
$ python treescan.py .
2.4 MB	./build/archive.zip
1.1 MB	./data/export.json
2 file(s) over 976.6 KB, 3.5 MB total
```

The file list is written to standard output. The summary is written to standard error, so the list can be redirected or piped without the summary:

```console
python treescan.py . > large-files.txt
python treescan.py . | sort
```

Sizes use binary units for display (`KB = 1024 bytes`). A file is reported only when its size is strictly greater than 1,000,000 bytes.

## Scan rules

The scanner:

- skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories;
- ignores symbolic links;
- skips files that disappear or become unreadable while the scan runs;
- keeps the original path format produced from the directory argument.

## Exit codes

- `0`: scan completed, including when no files matched;
- `2`: the argument is missing, an extra argument was supplied, `--help` or `-h` was used, or the path is not a directory.

## Library use

`scanner.py` exposes `scan(root)`, which yields `(path, size)` pairs for matching files:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

The size threshold is available as `scanner.SIZE_LIMIT_BYTES`. Skipped directory names are available as `scanner.SKIP_DIRS`.

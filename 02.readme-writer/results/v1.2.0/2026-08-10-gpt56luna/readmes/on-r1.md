# treescan

`treescan.py` lists files larger than 1,000,000 bytes below a directory. Results are sorted from largest to smallest.

## Requirements

- Python 3

The tool uses only the Python standard library.

## Usage

```text
python treescan.py <directory>
```

Example:

```text
$ python treescan.py ./readme-example
1.4 MB	./readme-example\\video.bin
976.6 KB	./readme-example\\cache.dat
```

The command also prints this summary to stderr:

```text
2 file(s) over 976.6 KB, 2.4 MB total
```

The file list is written to stdout. The summary is written to stderr, so the list can be redirected or piped without the summary:

```text
python treescan.py ./project > large-files.txt
python treescan.py ./project | sort
```

Each result contains a human-readable size, a tab, and the file path.

## Scan rules

- Files must be strictly larger than 1,000,000 bytes.
- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories are skipped.
- Symbolic links are skipped.
- Files that disappear or become unreadable during the scan are skipped.
- The size limit is defined in `scanner.py` as `SIZE_LIMIT_BYTES`.

## Exit status

- `0`: scan completed.
- `2`: the argument is missing, extra, `--help`, `-h`, or is not a directory.

## Python API

`scanner.scan(root)` yields `(path, size)` pairs for matching files:

```python
import scanner

for path, size in scanner.scan("./project"):
    print(size, path)
```

The command-line entry point is `treescan.py`.

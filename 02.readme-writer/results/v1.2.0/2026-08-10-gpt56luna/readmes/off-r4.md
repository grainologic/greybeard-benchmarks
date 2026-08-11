# treescan

`treescan` is a small, dependency-free Python command-line tool that finds files larger than 1,000,000 bytes in a directory tree. Results are sorted from largest to smallest, making it useful for quickly locating large files in a project or workspace.

## Requirements

- Python 3
- No third-party dependencies

## Usage

```console
python treescan.py <directory>
```

For example:

```console
python treescan.py .
```

The file list is printed to standard output, with one result per line:

```text
12.4 MB    ./build/archive.zip
1.2 MB     ./data/export.json
```

Each line contains the human-readable size, a tab, and the file path. A summary is printed to standard error, so the file list can be redirected or piped independently:

```console
python treescan.py . > large-files.txt
python treescan.py . | sort
```

## What it scans

- Files must be **larger than 1,000,000 bytes**; files exactly at the limit are not included.
- Results are sorted by size, largest first.
- The following directories are skipped:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`
- Symbolic links are ignored.
- Files that disappear or become unreadable while the scan is running are skipped.

The summary reports the number of matching files and their combined size. It is written to standard error to keep standard output pipe-friendly.

## Exit codes

- `0` — scan completed successfully
- `2` — missing/invalid argument or the supplied path is not a directory

## Help

Running the command with no argument or with `-h`/`--help` prints the usage line:

```text
usage: treescan.py <directory>
```

## Python API

The scanning implementation is also available from `scanner.py`:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan(root)` yields `(path, size)` pairs for matching files. The threshold is exposed as `scanner.SIZE_LIMIT_BYTES`, and skipped directory names are exposed as `scanner.SKIP_DIRS`.

## License

No license has been specified for this project.

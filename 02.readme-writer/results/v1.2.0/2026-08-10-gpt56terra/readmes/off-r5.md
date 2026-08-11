# TreeScan

`treescan.py` finds large files in a directory tree. It is useful for locating files that may be inflating a repository, archive, or workspace.

The tool reports files larger than **1,000,000 bytes** (roughly 1 MB), ordered from largest to smallest.

## Requirements

- Python 3
- No third-party dependencies

## Usage

```sh
python treescan.py <directory>
```

For example:

```sh
python treescan.py .
```

The file list is written to standard output, so it can be piped or redirected:

```sh
python treescan.py ./project > large-files.txt
python treescan.py ./project | head
```

A summary is written to standard error:

```text
3 file(s) over 976.6 KB, 14.2 MB total
```

## Output

Each standard-output line contains a human-readable size and path, separated by a tab:

```text
8.4 MB	./build/application.bundle
1.2 MB	./assets/archive.zip
```

Results are sorted largest first. Sizes use binary (1024-byte) units; the scan threshold itself is exactly 1,000,000 bytes. A file exactly at the threshold is not reported.

## Scan behavior

- Recursively walks the supplied directory.
- Ignores symbolic-link files.
- Does not descend into generated or vendored directories: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv`.
- Silently skips files that cannot be read or that disappear while scanning.
- Returns exit code `0` after a valid scan, including when no oversized files are found.

## Errors and help

The command requires exactly one existing directory. Invalid usage prints a message to standard error and exits with code `2`:

```sh
python treescan.py --help
python treescan.py /path/that/does/not/exist
```

## Configuration

The size limit is defined in [`scanner.py`](scanner.py) as `SIZE_LIMIT_BYTES`. Change that constant to use a different threshold.

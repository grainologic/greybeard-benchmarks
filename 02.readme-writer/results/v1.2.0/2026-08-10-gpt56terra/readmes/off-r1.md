# treescan

`treescan` is a small, dependency-free Python command-line tool for finding large files in a directory tree. It reports every file larger than **1,000,000 bytes** (about 976.6 KiB), ordered from largest to smallest.

## Requirements

- Python 3
- No third-party packages

## Usage

```bash
python treescan.py <directory>
```

For example:

```bash
python treescan.py .
python treescan.py /path/to/project
```

On systems where the script is executable, it can also be run directly:

```bash
./treescan.py /path/to/project
```

## Output

Matching files are written to standard output, one per line, with a human-readable size followed by a tab and the file path:

```text
3.4 MB	./build/archive.zip
1.2 MB	./data/export.json
```

A summary is written to standard error, keeping standard output suitable for pipes and redirection:

```text
2 file(s) over 976.6 KB, 4.6 MB total
```

For example, save only the file list:

```bash
python treescan.py . > large-files.txt
```

## Scan behavior

- Recursively walks the supplied directory.
- Includes files whose size is **strictly greater than** 1,000,000 bytes.
- Sorts matches by size in descending order.
- Does not follow or report symbolic links.
- Prunes common generated or vendored directories:
  - `.git`, `.hg`, `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`
- Silently skips files that cannot be read or disappear while the scan is running.

## Exit codes

- `0` — scan completed successfully.
- `2` — missing/invalid directory argument, or `-h`/`--help` was requested.

## Configuration

The threshold and pruned directory names are defined in [`scanner.py`](scanner.py):

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Adjust these values if your project needs a different limit or exclusion list.

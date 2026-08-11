# treescan

`treescan` finds files larger than 1 MB in a directory tree. Results are sorted from largest to smallest, making it useful for quickly locating unexpectedly large files in a project, workspace, or build directory.

## Requirements

- Python 3.6 or newer
- No third-party dependencies

## Usage

```text
python treescan.py <directory>
```

For example:

```bash
python treescan.py .
python treescan.py ~/projects/my-app
```

The file list is written to standard output, one file per line, with the formatted size followed by the path:

```text
12.4 MB	./build/assets/app.js
2.1 MB	./data/example.db
```

A summary is written to standard error:

```text
2 file(s) over 976.6 KB, 14.5 MB total
```

Because the summary uses standard error, the file list can be redirected or piped independently:

```bash
python treescan.py . > large-files.txt
python treescan.py . | sort
```

## What is scanned

- Files larger than `1,000,000` bytes are reported. Files exactly at the limit are not reported.
- Results are sorted by size in descending order.
- Symbolic links are ignored.
- The following directories are pruned automatically:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`
- Files that disappear or become unreadable while scanning are skipped.

The size threshold and skipped-directory set are defined in `scanner.py` and can be changed there if needed.

## Exit status

- `0` — scan completed successfully
- `2` — no directory was supplied, help was requested, or the supplied path is not a directory

## Python API

The scanning logic is also available as a small Python module:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan(root)` yields `(path, size)` pairs and does not sort them; `treescan.py` performs the sorting and formatting for the command-line interface.

## License

No license has been specified for this project.

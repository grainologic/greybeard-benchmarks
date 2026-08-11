# treescan

`treescan` is a small, dependency-free Python command-line tool for finding large files in a directory tree. It reports files larger than 1 MiB, lists them from largest to smallest, and writes a summary to standard error so the file list can be safely piped to another command.

## Requirements

- Python 3.6 or newer
- No third-party packages

## Usage

```text
python treescan.py <directory>
```

For example:

```bash
python treescan.py .
```

Example output:

```text
12.4 MB\t./assets/archive.zip
2.1 MB\t./build/app.js
2 file(s) over 976.6 KB, 14.5 MB total
```

The file entries are printed to standard output. The final summary is printed to standard error, which keeps standard output suitable for pipelines:

```bash
python treescan.py . > large-files.txt
python treescan.py . | cut -f2-
```

## Behavior

- Reports regular files larger than `1,000,000` bytes (`SIZE_LIMIT_BYTES` in `scanner.py`). The display uses binary units, so the threshold is shown as approximately `976.6 KB`.
- Sorts results by file size, largest first.
- Prints each result as `<human-readable size>\t<path>`.
- Skips symbolic links.
- Prunes these directories while walking:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`
- Ignores files that disappear or become unreadable during the scan.
- Does not modify any files.

## Exit status

- `0` when the scan completes successfully, including when no large files are found.
- `2` when the argument is missing, an option such as `--help` is supplied, or the path is not a directory.

## Python API

The scanning logic is also available from `scanner.py`:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan(root)` yields `(path, size)` pairs for files over the configured limit. To change the limit, adjust `scanner.SIZE_LIMIT_BYTES` before scanning:

```python
scanner.SIZE_LIMIT_BYTES = 10_000_000
```

## License

No license has been specified for this project.

# treescan

Lists files larger than 1,000,000 bytes below a directory.

## Usage

Requires Python 3.

```sh
python treescan.py <directory>
```

Each matching file is written to standard output as `size<TAB>path`, largest first. The count and combined size go to standard error, so the file list can be piped. Files exactly 1,000,000 bytes are excluded.

The scan skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv`. It ignores symlinked files and files that disappear or cannot be read during the scan.

`--help` and an invalid directory print an error and exit with status 2. A completed scan exits with status 0.

Change `SIZE_LIMIT_BYTES` in `scanner.py` to use a different threshold.

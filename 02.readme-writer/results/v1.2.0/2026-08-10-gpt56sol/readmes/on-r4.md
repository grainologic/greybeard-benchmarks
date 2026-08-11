# TreeScan

TreeScan lists files larger than 1,000,000 bytes under a directory. Results are sorted from largest to smallest.

## Requirements

Python 3. TreeScan has no third-party dependencies.

## Usage

Run it from the repository directory:

```console
$ python treescan.py <directory>
```

For each matching file, stdout contains its human-readable size, a tab, and its path. A summary is written to stderr. Redirect stdout to save only the file list:

```console
$ python treescan.py . > large-files.txt
```

An invalid path or missing argument exits with status 2:

```console
$ python treescan.py missing
treescan: not a directory: missing
```

## Scan rules

- Files must be larger than 1,000,000 bytes. Files exactly that size are omitted.
- Symbolic links are omitted.
- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories are not scanned.
- Files that disappear or become unreadable during the scan are skipped.

To change the threshold, edit `SIZE_LIMIT_BYTES` in `scanner.py`.

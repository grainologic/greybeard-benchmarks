# treescan

`treescan.py` lists files larger than 1,000,000 bytes under a directory. It sorts the results from largest to smallest and writes a total to stderr, so the file list can be piped to another command.

## Requirements

- Python 3

No third-party packages are required.

## Usage

```text
python treescan.py <directory>
```

Example:

```text
python treescan.py .
```

Each matching file is printed to stdout as a human-readable size, a tab, and its path:

```text
1.0 MB    ./build/data.bin
976.6 KB  ./archive.zip
```

The summary is printed to stderr:

```text
2 file(s) over 976.6 KB, 2.0 MB total
```

Because the summary uses stderr, stdout can be redirected or piped without including it:

```text
python treescan.py . > large-files.txt
python treescan.py . | sort
```

## Scan rules

- Files must be larger than 1,000,000 bytes. A file of exactly 1,000,000 bytes is excluded.
- Results are sorted by size, largest first.
- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories are skipped.
- Symlinks are ignored.
- Files that disappear or cannot be read during the scan are skipped.
- The supplied path must be an existing directory.

## Exit status

- `0` for a completed scan
- `2` for invalid arguments or a path that is not a directory

## Files

- `treescan.py`: command-line entry point
- `scanner.py`: directory traversal and filtering

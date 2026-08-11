# treescan

`treescan.py` lists files larger than 1,000,000 bytes in a directory tree.

It prints the largest files first. The file list goes to stdout, so it can be piped to another command. A count and total size go to stderr.

## Requirements

- Python 3
- No third-party packages

## Usage

```text
python treescan.py <directory>
```

Example:

```text
$ python treescan.py .
1.4 MB	./assets/archive.bin
976.6 KB	./cache/data.db
2 file(s) over 976.6 KB, 2.4 MB total
```

The summary is written to stderr. To save only the file list:

```text
python treescan.py . > large-files.txt
```

To save both streams:

```text
python treescan.py . > large-files.txt 2> summary.txt
```

## Scan rules

- Files must be strictly larger than 1,000,000 bytes.
- Results are sorted from largest to smallest.
- Symbolic links are skipped.
- These directories are pruned: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv`.
- Files that disappear or become unreadable during the scan are skipped.
- Sizes use binary units for display: `KB`, `MB`, and `GB` are multiples of 1024.

## Exit codes

- `0`: scan completed
- `2`: invalid usage or the argument is not a directory

Use `-h` or `--help` to print the usage line. It exits with code `2`, like other usage errors.

## Files

- `treescan.py`: command-line interface, sorting, formatting, and summary output
- `scanner.py`: directory walking and file filtering

## License

No license file is included in this repository.

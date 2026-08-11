# treescan

`treescan.py` lists files larger than 1,000,000 bytes under a directory. Results are sorted from largest to smallest, with a summary written to stderr so the file list can be piped to another command.

## Requirements

- Python 3.6 or newer
- No third-party dependencies

## Usage

```text
python3 treescan.py <directory>
```

Example:

```console
$ python3 treescan.py .
2.4 MB	./data/archive.bin
1.1 MB	./build/output.js
2 file(s) over 976.6 KB, 3.5 MB total
```

The file list is written to stdout. The summary and usage errors are written to stderr.

```console
python3 treescan.py . > large-files.txt
python3 treescan.py . 2> summary.txt
```

## What it scans

`treescan`:

- reports files strictly larger than 1,000,000 bytes;
- sorts results by size, largest first;
- skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories;
- skips symlinked files and does not follow symlinked directories;
- skips files that disappear or become unreadable during the scan.

Sizes use binary units: 1 KB is 1,024 bytes.

## Exit status

- `0`: scan completed;
- `2`: the argument count is invalid, help was requested, or the path is not a directory.

## Files

- `treescan.py`: command-line interface and output formatting.
- `scanner.py`: directory traversal and file filtering.

## License

No license has been specified.

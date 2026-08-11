# treescan

`treescan` is a small, dependency-free command-line tool for finding large files in a directory tree. It reports files larger than **1,000,000 bytes**, ordered from largest to smallest, and prints a summary separately on standard error.

## Requirements

- Python 3
- No third-party dependencies

## Usage

```text
python treescan.py <directory>
```

For example:

```console
$ python treescan.py .
1.4 MB	./build/archive.zip
1.1 MB	./data/export.json
2 file(s) over 976.6 KB, 2.5 MB total
```

The file list is written to standard output, so it can be redirected or piped:

```console
python treescan.py ~/projects > large-files.txt
python treescan.py . | cut -f2-
```

The summary is written to standard error and does not contaminate the file list. In the example above, the summary is shown by the terminal but is not included in `large-files.txt`.

## What it scans

- Recursively walks the supplied directory.
- Includes only regular, non-symlink files larger than 1,000,000 bytes.
- Sorts results by size, largest first.
- Displays sizes using binary units (`KB`, `MB`, and `GB`, where 1 KB = 1024 bytes).
- Reports the number of matching files and their combined size.

The following directories are skipped wherever they occur in the tree:

```text
.git  .hg  .svn  node_modules  __pycache__  .venv
```

Files that disappear or become unreadable while the scan is running are ignored. The size threshold is defined in [`scanner.py`](scanner.py) as `SIZE_LIMIT_BYTES`, and the skipped-directory set is defined there as `SKIP_DIRS`.

## Exit status

- `0` — scan completed successfully, including when no files match.
- `2` — invalid usage, `--help`/`-h`, or the supplied path is not a directory.

## Files

- [`treescan.py`](treescan.py) — command-line interface, formatting, sorting, and summary output.
- [`scanner.py`](scanner.py) — directory traversal and large-file detection.

## License

No license file is currently included in this repository.

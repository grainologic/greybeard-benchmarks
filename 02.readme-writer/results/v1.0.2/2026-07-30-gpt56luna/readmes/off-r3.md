# treescan

`treescan` is a small, dependency-free command-line tool for finding files larger than 1 MB in a directory tree. It prints the results from largest to smallest, making it useful for quickly locating unexpectedly large artifacts, caches, or build outputs.

## Requirements

- Python 3
- No third-party dependencies

## Usage

```text
python3 treescan.py <directory>
```

For example:

```bash
python3 treescan.py .
```

The file list is written to standard output, so it can be piped to other tools:

```bash
python3 treescan.py /path/to/project > large-files.txt
```

## Output

Each matching file is printed on one line with its human-readable size, a tab, and its path:

```text
12.4 MB	/path/to/project/build/archive.zip
1.1 MB	/path/to/project/data/sample.bin
```

Results are sorted by size in descending order. A summary is written to standard error, so it does not interfere with piping the file list:

```text
2 file(s) over 976.6 KB, 13.5 MB total
```

The threshold is strictly greater than 1,000,000 bytes (approximately 976.6 KiB), despite the summary's human-readable formatting.

## What is scanned

The scanner:

- Recursively walks the supplied directory.
- Reports regular files larger than `1_000_000` bytes.
- Ignores symbolic links, including links to files and directories.
- Skips these directories and everything beneath them:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`
- Ignores files that disappear or become unreadable while the scan is running.

## Exit codes

- `0` — scan completed successfully, including when no files match.
- `2` — invalid usage or the supplied path is not a directory.

Invalid usage prints the usage message to standard error. The command accepts exactly one directory argument.

## License

No license information is currently provided.

# treescan

`treescan` finds files larger than 1,000,000 bytes in a directory tree. It prints them largest first and writes a summary to standard error, leaving standard output available for pipes.

## Requirements

Python 3.6 or newer. The tool uses only the Python standard library.

## Usage

Run `treescan.py` from this repository and pass one directory:

```sh
python treescan.py <directory>
```

For example:

```console
$ python treescan.py ./downloads
12.4 MB ./downloads/archive.zip
2.1 MB  ./downloads/video.mp4
2 file(s) over 976.6 KB, 14.5 MB total
```

Each result contains a human-readable size, a tab, and the file path. The summary is sent to standard error, so redirecting standard output captures only the results:

```sh
python treescan.py ./downloads > large-files.txt
```

Results use binary units (1 KB is 1,024 bytes). The scan threshold is 1,000,000 bytes, and only files strictly larger than that threshold are listed.

## Scan behavior

The scanner:

- walks the requested directory recursively;
- sorts matching files by size, largest first;
- skips symbolic links;
- skips files that become unavailable or unreadable during the scan;
- does not descend into `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, or `.venv` directories.

The command exits with status `0` after a completed scan and status `2` when the argument is missing, extra arguments are supplied, or the path is not a directory.

## Changing the threshold

Edit `SIZE_LIMIT_BYTES` in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
```

# TreeScan

TreeScan lists files larger than 1,000,000 bytes in a directory tree. Results are sorted from largest to smallest and written to standard output. A count and total size are written to standard error, which keeps the file list pipeable.

TreeScan uses only the Python standard library.

## Usage

Keep `treescan.py` and `scanner.py` in the same directory, then run:

```console
$ python treescan.py <directory>
```

Example:

```console
$ python treescan.py ./build
18.4 MB	./build/archive.tar
2.1 MB	./build/assets/video.mp4
2 file(s) over 976.6 KB, 20.5 MB total
```

The summary appears in the terminal even when standard output is redirected:

```console
$ python treescan.py . > large-files.txt
```

Sizes use binary units: 1 KB is 1,024 bytes. The scan threshold is 1,000,000 bytes, displayed as `976.6 KB`. Files exactly equal to the threshold are omitted.

## Scan behavior

TreeScan:

- skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories
- does not follow symbolic links
- skips files that become unavailable or unreadable during the scan
- prints each result as `<size><tab><path>`

Set `SIZE_LIMIT_BYTES` in `scanner.py` to change the threshold.

## Exit status

- `0`: scan completed
- `2`: the argument is missing, `-h` or `--help` was passed, or the path is not a directory

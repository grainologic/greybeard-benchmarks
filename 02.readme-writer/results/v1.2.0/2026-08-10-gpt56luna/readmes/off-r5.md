# treescan

`treescan` is a small, dependency-free Python command-line tool that finds files larger than 1,000,000 bytes in a directory tree. Results are sorted from largest to smallest, making it useful for quickly locating unexpectedly large files in a project or workspace.

## Requirements

- Python 3.6 or newer
- No third-party dependencies

## Usage

```text
python treescan.py <directory>
```

For example:

```console
$ python treescan.py .
2.4 MB\t./build/app.bundle.js
1.2 MB\t./data/export.json
2 file(s) over 976.6 KB, 3.6 MB total
```

The file list is written to standard output, one file per line, with the formatted size followed by a tab and the path. The summary is written to standard error, so the file list can be redirected or piped without including the summary:

```console
python treescan.py . > large-files.txt
python treescan.py . | cut -f2-
```

The threshold is currently fixed at **1,000,000 bytes**. Files must be larger than the threshold; a file exactly 1,000,000 bytes is not reported.

## What is scanned

The scanner:

- walks recursively below the supplied directory;
- skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories;
- ignores symbolic links;
- skips files that disappear or become unreadable while scanning; and
- reports regular files larger than the threshold.

Sizes are displayed using binary units (`KB`, `MB`, and `GB`, where 1 KB = 1024 bytes), while the threshold itself is measured in bytes.

## Exit status

- `0` — scan completed successfully, including when no files matched;
- `2` — invalid arguments or the supplied path is not a directory.

## Python API

The lower-level scanner is available from `scanner.py`:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan(root)` yields `(path, size)` pairs and uses `scanner.SIZE_LIMIT_BYTES` for the threshold.

## License

No license is currently specified for this project.

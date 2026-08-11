# treescan

`treescan` is a small, dependency-free Python command-line tool for finding files larger than 1,000,000 bytes in a directory tree. Results are printed from largest to smallest, making it useful for quickly locating unexpectedly large files in a project or workspace.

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
2.4 MB	./build/archive.zip
1.1 MB	./data/export.json
2 file(s) over 976.6 KB, 3.5 MB total
```

The file list is written to standard output, while the summary is written to standard error. This keeps the results pipeable:

```console
python treescan.py . > large-files.txt
python treescan.py . | sort -k2
```

The command exits with status `0` after a successful scan. It exits with status `2` when the argument is missing, help is requested, or the supplied path is not a directory.

## What is scanned

By default, a file is reported only when its size is **greater than** 1,000,000 bytes. The following directories are skipped:

- `.git`
- `.hg`
- `.svn`
- `node_modules`
- `__pycache__`
- `.venv`

Symlinks are ignored, and files that disappear or become unreadable while the tree is being scanned are skipped rather than causing the scan to fail.

## Output

Each result contains a human-readable size, a tab, and the file path:

```text
<size>\t<path>
```

Sizes are displayed using 1024-byte units (`KB`, `MB`, and `GB`). The summary reports the number of matching files and their combined size on standard error.

## Python API

The scanning logic is also available from `scanner.py`:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan(root)` yields `(path, size)` pairs and uses the same size threshold and directory exclusions as the command-line tool. The threshold can be changed in code by assigning a different value to `scanner.SIZE_LIMIT_BYTES`.

## License

No license information is currently provided for this project.

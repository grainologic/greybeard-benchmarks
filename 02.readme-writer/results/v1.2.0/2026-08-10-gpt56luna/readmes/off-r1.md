# treescan

`treescan` finds files larger than 1,000,000 bytes in a directory tree. Results are sorted from largest to smallest, making it useful for quickly locating unexpectedly large files before committing, archiving, or deploying a project.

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
2.4 MB	./build/archive.zip
1.1 MB	./data/export.json
2 file(s) over 976.6 KB, 3.5 MB total
```

The file list is written to **stdout**, while the summary is written to **stderr**. This keeps the results pipeable:

```console
python treescan.py . > large-files.txt
```

The command accepts exactly one argument. Use `-h` or `--help` to display the usage line:

```console
$ python treescan.py --help
usage: treescan.py <directory>
```

## What is scanned

- Files must be strictly larger than 1,000,000 bytes to be reported.
- Results are sorted by file size, largest first.
- Sizes are displayed using binary units (`KB`, `MB`, and `GB`, where 1 KB = 1024 bytes).
- The summary reports the number of matching files and their combined size.
- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories are skipped.
- Symbolic-link files are ignored.
- Files that disappear or become unreadable during the scan are skipped.

The threshold and skipped-directory list are defined in `scanner.py` and can be changed there if needed.

## Exit status

- `0` — scan completed successfully, including when no files match.
- `2` — invalid usage or the supplied path is not a directory.

## Python API

The scanning logic is also available as a generator:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan()` yields `(path, size)` pairs for matching files and does not sort them; `treescan.py` performs the sorting and formatting for the command-line interface.

## License

No license information is currently specified for this project.

# treescan

`treescan` is a small, dependency-free Python utility that finds files larger than
1,000,000 bytes in a directory tree. Results are sorted from largest to smallest,
which makes it useful for quickly locating unexpectedly large files in a project,
checkout, or build directory.

## Requirements

- Python 3.6+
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

The file list is written to standard output. The summary is written to standard
error, so the list can be piped or redirected without including the summary:

```console
python treescan.py . > large-files.txt
python treescan.py . | sort -k2
```

Use `-h` or `--help` to display the usage line. The command expects exactly one
argument and returns exit status `2` for invalid arguments or when the argument
is not a directory.

## What it scans

- Files strictly larger than `1,000,000` bytes are reported.
- Results are printed as `<size>\t<path>`, largest first.
- Sizes use binary units (`KB`, `MB`, and `GB`, where 1 KB = 1024 bytes).
- The summary reports the number of matching files and their combined size.
- Files in `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv`
  directories are excluded.
- Symbolic links are ignored, and symlinked directories are not followed.
- Files that disappear or become unreadable while scanning are skipped.

The threshold and excluded directory names are defined in `scanner.py`, so they
can be changed for local use if needed.

## Project layout

- `treescan.py` — command-line interface, sorting, formatting, and output.
- `scanner.py` — directory traversal and filtering logic.

## License

No license has been specified for this project.

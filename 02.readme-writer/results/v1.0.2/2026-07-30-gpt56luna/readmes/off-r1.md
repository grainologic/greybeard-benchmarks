# treescan

`treescan` is a small, dependency-free command-line tool for finding files larger than 1,000,000 bytes in a directory tree. Results are sorted from largest to smallest, making it useful for quickly locating unexpectedly large files before committing, archiving, or transferring a project.

## Requirements

- Python 3
- No third-party packages

## Usage

```text
python treescan.py <directory>
```

For example:

```text
python treescan.py .
```

On systems where the executable bit is available, it can also be run as:

```text
./treescan.py /path/to/project
```

## Output

The file list is written to standard output, with one result per line:

```text
12.4 MB    ./build/archive.zip
1.3 MB     ./data/export.json
```

Each line contains the formatted size, a tab, and the file path. Files are listed in descending size order. A summary is written to standard error so the file list remains safe to pipe or redirect:

```text
2 file(s) over 976.6 KB, 13.7 MB total
```

For example, save only the file list while still seeing the summary in the terminal:

```sh
python treescan.py . > large-files.txt
```

Or pipe the list to another command:

```sh
python treescan.py . | cut -f2-
```

## What is scanned

- Files must be **strictly larger than 1,000,000 bytes** to be reported.
- Results include files at any depth below the supplied directory.
- Sizes use binary units (`KB`, `MB`, and `GB`, based on 1024 bytes).
- The following directories are skipped wherever they occur:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`
- Symbolic-link files are ignored. Directory traversal does not follow directory symlinks.
- Files that disappear or become unreadable while the scan is running are skipped.

The size threshold and skipped-directory list are defined in `scanner.py`.

## Exit status

- `0` — scan completed successfully, including when no files match.
- `2` — invalid usage, help requested, or the supplied path is not a directory.

```text
python treescan.py --help
python treescan.py /path/that/does/not/exist
```

Both commands print a usage or error message to standard error.

## Project files

- `treescan.py` — command-line interface, sorting, formatting, and summary output.
- `scanner.py` — directory traversal and filtering logic.

## License

No license has been specified for this project.

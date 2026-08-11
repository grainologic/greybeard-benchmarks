# treescan

`treescan.py` finds files larger than 1,000,000 bytes in a directory tree. It prints the matches from largest to smallest and sends a summary to stderr, so the file list can be piped to another command.

## Requirements

- Python 3
- No third-party packages

## Usage

```sh
python treescan.py <directory>
```

On Unix, the script can also be run directly:

```sh
./treescan.py <directory>
```

Each matching file is printed as:

```text
<size>\t<path>
```

The summary has this form:

```text
<count> file(s) over <limit>, <total> total
```

Sizes use binary units (`KB`, `MB`, and `GB`). The limit is displayed as `976.6 KB`, which is the formatted value of 1,000,000 bytes.

## Example

```sh
python treescan.py ./build > large-files.txt
```

The command returns status 0 after a scan. It returns status 2 when the argument is missing, more than one argument is supplied, or the path is not a directory. `-h` and `--help` print the usage line and return status 2.

## Scan rules

- Files must be strictly larger than 1,000,000 bytes. A file of exactly 1,000,000 bytes is excluded.
- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories are skipped.
- Symlinked files are skipped.
- Files that disappear or become unreadable while scanning are skipped.

## Python API

`scanner.scan(root)` yields `(path, size)` pairs for matching files:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

The API uses the same scan rules and the `scanner.SIZE_LIMIT_BYTES` limit.

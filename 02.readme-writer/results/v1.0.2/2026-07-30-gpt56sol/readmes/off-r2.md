# TreeScan

TreeScan is a small, dependency-free command-line tool for finding large files in a directory tree. It prints matching files from largest to smallest and writes a summary to standard error, keeping the file list on standard output easy to pipe into other commands.

By default, a file is considered large when it is **strictly larger than 1,000,000 bytes**.

## Requirements

- Python 3
- No third-party packages

## Usage

Run TreeScan with exactly one directory:

```sh
python treescan.py <directory>
```

On systems where the script is executable, you can also run:

```sh
./treescan.py <directory>
```

For example:

```sh
python treescan.py ~/Downloads
```

Example output:

```text
2.4 GB  /home/user/Downloads/archive.img
18.7 MB /home/user/Downloads/video.mp4
```

The actual separator between the displayed size and path is a tab. Results are written to standard output. A summary such as the following is written to standard error:

```text
2 file(s) over 976.6 KB, 2.4 GB total
```

Sizes are displayed using binary scaling (1 KB = 1,024 bytes), while the default matching threshold is the decimal value 1,000,000 bytes.

### Piping results

Because the summary is sent to standard error, standard output can be redirected independently:

```sh
python treescan.py . > large-files.txt
```

To suppress the summary:

```sh
python treescan.py . 2>/dev/null
```

## Scan behavior

TreeScan:

- recursively walks the requested directory;
- reports regular, non-symlink files larger than the configured limit;
- sorts results by size, largest first;
- skips symlinks;
- ignores files that disappear or become unreadable during the scan; and
- prunes common generated, vendored, and version-control directories:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`

The complete result set is collected in memory before output so that it can be sorted.

## Configuration

There are currently no command-line options for changing the threshold or excluded directories. To customize them, edit the constants in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

A file must be larger than `SIZE_LIMIT_BYTES`; a file exactly equal to the limit is not reported.

## Python API

The scanner can also be imported from Python:

```python
import scanner

for path, size in scanner.scan("/path/to/directory"):
    print(path, size)
```

`scanner.scan(root)` is a generator that yields `(path, size_in_bytes)` tuples in filesystem traversal order. Sorting and human-readable formatting are handled by the command-line entry point in `treescan.py`.

## Exit status

- `0`: scan completed successfully
- `2`: the argument was missing, help was requested, too many arguments were supplied, or the supplied path was not a directory

Display the usage line with:

```sh
python treescan.py --help
```

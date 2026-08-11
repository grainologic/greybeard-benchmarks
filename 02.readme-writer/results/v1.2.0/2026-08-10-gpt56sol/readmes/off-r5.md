# treescan

`treescan` is a small, dependency-free Python utility for finding large files in a directory tree. It reports every file larger than 1,000,000 bytes, sorted from largest to smallest, and prints a summary separately so the results remain easy to pipe into other commands.

## Requirements

- Python 3
- No third-party packages

## Usage

Run the script with the directory to scan:

```sh
python treescan.py <directory>
```

On Unix-like systems, you can also make the script executable and run it directly:

```sh
chmod +x treescan.py
./treescan.py <directory>
```

For example:

```sh
python treescan.py ./build
```

Example output:

```text
18.4 MB ./build/archive.zip
2.7 MB  ./build/assets/video.mp4
```

A summary is written to standard error:

```text
2 file(s) over 976.6 KB, 21.1 MB total
```

Each result line contains a human-readable size, a tab, and the file path. Results are written to standard output, while the summary and usage errors are written to standard error. This makes it possible to redirect only the file list:

```sh
python treescan.py . > large-files.txt
```

## Behavior

- Reports files **strictly larger than 1,000,000 bytes**.
- Sorts results by size in descending order.
- Displays sizes using 1024-byte units (`KB`, `MB`, and `GB`).
- Does not follow or report symbolic links.
- Skips files that become inaccessible or disappear during the scan.
- Prunes common generated, vendored, and metadata directories:
  - `.git`
  - `.hg`
  - `.svn`
  - `node_modules`
  - `__pycache__`
  - `.venv`

The directory names above are skipped wherever they occur in the scanned tree.

## Exit status

- `0` — the scan completed successfully, including when no large files were found.
- `2` — the arguments are invalid or the supplied path is not a directory.

## Python API

The scanning logic can also be imported from `scanner.py`:

```python
from scanner import scan

for path, size in scan("."):
    print(path, size)
```

`scan(root)` yields `(path, size)` tuples in filesystem traversal order. Sorting and human-readable formatting are handled by the command-line script.

To change the threshold when using the module, set `scanner.SIZE_LIMIT_BYTES` before scanning:

```python
import scanner

scanner.SIZE_LIMIT_BYTES = 10 * 1024 * 1024
results = list(scanner.scan("."))
```

## Project files

- `treescan.py` — command-line interface, sorting, formatting, and summary output.
- `scanner.py` — directory traversal and file filtering logic.

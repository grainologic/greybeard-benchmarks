# TreeScan

TreeScan lists files larger than 1,000,000 bytes under a directory. Results are sorted from largest to smallest.

## Requirements

Python 3. TreeScan has no third-party dependencies.

## Usage

Run it from the directory containing `treescan.py` and `scanner.py`:

```sh
python treescan.py <directory>
```

On Unix-like systems, the executable script can also be run directly:

```sh
./treescan.py <directory>
```

Each matching file is written to standard output as a human-readable size, a tab, and its path:

```text
2.5 GB	example\backups\archive.tar
18.2 MB	example\data\export.csv
```

A summary is written to standard error, so standard output can be piped safely:

```sh
python treescan.py . > large-files.txt
```

The scan:

- reports files strictly larger than 1,000,000 bytes
- skips symbolic links
- skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories
- skips files that disappear or become unreadable during the scan

To change the threshold, edit `SIZE_LIMIT_BYTES` in `scanner.py`.

## Exit status

`0` means the scan completed. `2` means the argument was missing, help was requested, or the supplied path was not a directory.

```sh
python treescan.py --help
```

```text
usage: treescan.py <directory>
```

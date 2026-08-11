# treescan

Lists files larger than 1,000,000 bytes under a directory, largest first.

## Run

Requires Python 3. From this directory:

```sh
python treescan.py <directory>
```

File records go to standard output as `size<TAB>path`. The summary goes to standard error, so the file list can be piped elsewhere.

```sh
python treescan.py . | cut -f2-
```

## Scan rules

- Includes files strictly larger than 1,000,000 bytes.
- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories.
- Skips symbolic links and files that cannot be read during the scan.

`treescan.py --help` prints usage and exits with status 2. A valid directory exits with status 0.

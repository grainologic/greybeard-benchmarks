# Treescan

Treescan lists files larger than 1,000,000 bytes in a directory tree. Results are sorted from largest to smallest.

## Requirements

Python 3. No third-party packages are required.

## Usage

Run Treescan from the repository directory:

```console
$ python treescan.py <directory>
```

For example:

```console
$ python treescan.py .readme-check
2.0 MB	.readme-check\archive.bin
1.4 MB	.readme-check\nested\data.csv
2 file(s) over 976.6 KB, 3.4 MB total
```

Each result contains a human-readable size and path separated by a tab. The file list goes to standard output; the summary goes to standard error. This keeps pipelines clean:

```console
$ python treescan.py /path/to/search > large-files.txt
```

Treescan returns exit code `0` after a scan and `2` for missing or invalid arguments.

## Scan behavior

- Files must be larger than 1,000,000 bytes. Files exactly that size are excluded.
- Symbolic links are ignored.
- Files that disappear or become unreadable during the scan are skipped.
- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories are skipped.
- Sizes use powers of 1024 and are displayed as `B`, `KB`, `MB`, or `GB`.

The size limit and skipped directory names are defined in `scanner.py` as `SIZE_LIMIT_BYTES` and `SKIP_DIRS`.

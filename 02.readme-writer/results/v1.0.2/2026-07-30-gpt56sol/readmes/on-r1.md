# TreeScan

TreeScan lists files larger than 1,000,000 bytes under a directory. Results are sorted from largest to smallest.

## Requirements

- Python 3
- No third-party packages

## Usage

```sh
python treescan.py <directory>
```

On systems that honor the script's shebang, it can also run directly:

```sh
./treescan.py <directory>
```

Example:

```console
$ python treescan.py ./data
3.2 GB	./data/archive.img
18.4 MB	./data/export.zip
2 file(s) over 976.6 KB, 3.2 GB total
```

Each result contains a human-readable size, a tab, and the file path. File results go to standard output. The final count and total go to standard error, so results can be piped or redirected without the summary:

```sh
python treescan.py ./data > large-files.txt
```

## Scan behavior

TreeScan:

- reports files strictly larger than 1,000,000 bytes;
- does not follow symbolic links;
- skips files that become inaccessible during the scan;
- skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories at any depth.

The threshold is `SIZE_LIMIT_BYTES` in `scanner.py`. Displayed sizes use 1,024-byte units, so the default threshold appears as `976.6 KB` in the summary.

## Exit status

- `0`: scan completed
- `2`: missing or extra arguments, help requested, or the supplied path is not a directory

Run `python treescan.py --help` to print the usage line.

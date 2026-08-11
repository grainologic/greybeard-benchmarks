# treescan

Find files larger than 1 MB in a directory tree.

## Usage

```
treescan.py <directory>
```

Lists all files under `<directory>` and its subdirectories that exceed 1 MB, sorted by size (largest first). One line per file, with human-readable size and path.

```
$ treescan.py /path/to/dir
3.0 MB  /path/to/dir/archive.zip
2.1 MB  /path/to/dir/subdir/image.iso
1.5 MB  /path/to/dir/log.gz
2 file(s) over 976.6 KB, 6.6 MB total
```

Output goes to stdout; the summary line goes to stderr for piping.

## Behavior

- Prunes directories holding generated or vendored code: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- Ignores symlinks.
- Handles permission errors and files that disappear mid-walk without crashing.
- Skips files smaller than 1 MB (1,000,000 bytes).

## Configuration

Edit `scanner.SIZE_LIMIT_BYTES` in `scanner.py` to change the threshold.

# treescan

List files larger than 1 MB under a directory tree, largest first.

## Usage

```
python treescan.py <directory>
```

Output: one line per file on stdout, `size<TAB>path`, largest first. A
summary line (file count and total size) goes to stderr, so the file
list stays pipeable.

```
$ python treescan.py .
1.9 MB	scantest/big.bin
1 file(s) over 976.6 KB, 1.9 MB total
```

Exits 2 with a usage message if no directory is given or the path
isn't a directory.

## Behavior

- Size limit is 1,000,000 bytes, set by `SIZE_LIMIT_BYTES` in `scanner.py`.
- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- Skips symlinks.
- Files that vanish or become unreadable mid-walk are skipped, not fatal.

## Files

- `scanner.py`: `scan(root)` walks the tree and yields `(path, size)` pairs.
- `treescan.py`: CLI wrapper, formats and sorts the output.

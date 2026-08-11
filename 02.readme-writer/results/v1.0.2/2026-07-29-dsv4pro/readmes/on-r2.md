# treescan

List files over 1 MB under a directory, largest first.

## Usage

```
treescan.py <directory>
```

Output is tab-separated `size path` to stdout, one file per line. A one-line summary goes to stderr so stdout stays pipeable:

```
$ treescan.py ~/src
2.4 MB  /home/user/src/assets/textures/bg.png
1.1 MB  /home/user/src/dist/bundle.js
3 file(s) over 1.0 MB, 4.3 MB total
```

## What it skips

- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`
- Symlinks
- Files that go unreadable or disappear mid-walk

## Size limit

`SIZE_LIMIT_BYTES` in `scanner.py`. Default is 1,000,000 bytes (~1 MB).

## Files

- `scanner.py`: `scan(root)` yields `(path, size)` tuples for callers
- `treescan.py`: CLI that sorts and prints the results

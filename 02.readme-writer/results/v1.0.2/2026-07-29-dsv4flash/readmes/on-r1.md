# treescan

List files larger than 1 MB under a directory tree, largest first.

## Usage

```
python treescan.py <directory>
```

Output is one tab-delimited line per file: size then path. A summary
line goes to stderr so the file list stays pipeable.

```
$ python treescan.py .
2.3 MB  ./data/dump.sql
1.1 MB  ./assets/logo.png
1 file(s) over 1.0 MB, 2.3 MB total
```

## Module

`scanner.scan(root)` yields `(path, size)` for every file under `root`
larger than `scanner.SIZE_LIMIT_BYTES` (1 MB). It skips `.git`,
`node_modules`, `__pycache__`, and similar generated or vendored
directories, ignores symlinks, and skips files that vanish or turn
unreadable mid-walk.

```python
import scanner
for path, size in scanner.scan("."):
    print(path, size)
```

## Limit

Change `SIZE_LIMIT_BYTES` in `scanner.py` to set a different threshold.

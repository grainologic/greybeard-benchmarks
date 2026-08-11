# treescan

Lists files larger than 1 MB under a directory tree, largest first.

```
$ treescan.py <directory>
5.0 MB    path/to/huge.bin
2.0 MB    path/to/big.bin
```

Output is one line per file, size then path, largest first. A summary line
goes to stderr, so stdout stays pipeable:

```
$ treescan.py . | head
```

## Behavior

- Scans recursively, pruned at `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, and `.venv`.
- Ignores symlinks and files that vanish or turn unreadable mid-walk.
- Exit codes: `0` on success, `2` on usage error (missing argument, `-h`,
  non-directory argument).

## Library use

`scanner.py` exposes the walk as a generator:

```python
import scanner

for path, size in scanner.scan(root):
    print(path, size)
```

The size limit is `scanner.SIZE_LIMIT_BYTES` (1,000,000).

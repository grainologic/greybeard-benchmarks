## treescan

Find large files in a directory tree.

### Usage

```
treescan.py <directory>
```

Scans under `directory` and prints every file over 1 MB, one per line, largest first. Format is size then path. Summary (file count, total size) goes to stderr so the list stays pipeable.

### Behavior

- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv` (these are slow and never the target)
- Ignores symlinks
- Recovers gracefully if files are deleted or become unreadable mid-walk
- Size limit is 1,000,000 bytes; change `SIZE_LIMIT_BYTES` in `scanner.py` to adjust

### Example

```
$ treescan.py .
5.2 MB	./build/artifact.bin
2.1 MB	./data/cache.db
1.3 MB	./dist/package.tar.gz
3 file(s) over 1.0 MB, 8.6 MB total
```

The summary line goes to stderr and will not appear in a pipeline.

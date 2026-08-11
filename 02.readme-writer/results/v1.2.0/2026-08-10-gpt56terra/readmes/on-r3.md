# treescan

Lists files larger than 1,000,000 bytes under a directory, largest first.

```sh
python treescan.py path/to/directory
```

Each result goes to stdout as `size<TAB>path`; the count and total go to stderr, so stdout can be piped elsewhere.

```text
976.6 KB	C:/tmp/tree/cache/nested.bin
976.6 KB	C:/tmp/tree/large.bin
```

```text
2 file(s) over 976.6 KB, 1.9 MB total
```

The scan is recursive. It skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv`; skips symlinks; and ignores files that cannot be read while walking.

`python treescan.py --help` prints usage and exits with status 2. The tool uses Python's standard library only.

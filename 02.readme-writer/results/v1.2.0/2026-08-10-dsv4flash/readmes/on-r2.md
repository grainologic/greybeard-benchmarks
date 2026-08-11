# treescan

Lists every file larger than 1 MB under a directory tree, largest first.

## Usage

```
python treescan.py <directory>
```

One line per file, `size<TAB>path`, printed to stdout so the list stays
pipeable. A summary line (file count and total size) goes to stderr.

```
$ python treescan.py /tmp/ts-test
3.0 MB	C:/Users/Aashish/AppData/Local/Temp/ts-test\big.bin
2.0 MB	C:/Users/Aashish/AppData/Local/Temp/ts-test\sub\mid.bin
2 file(s) over 976.6 KB, 5.0 MB total
```

Exit code is 2 for a missing argument, `-h`/`--help`, or a path that is not
a directory; otherwise 0.

## What is skipped

- The directories `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and
  `.venv`, which hold generated or vendored content and are slow to walk.
- Symlinks.
- Files that vanish or become unreadable mid-walk.

## Layout

- `treescan.py` is the command-line entry point.
- `scanner.py` holds the walk. The 1 MB threshold is `SIZE_LIMIT_BYTES` in
  `scanner.py`; nothing on the command line changes it.

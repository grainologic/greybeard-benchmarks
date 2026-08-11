# treescan

Lists every file larger than 1 MB under a directory, largest first.

## Usage

```
python treescan.py <directory>
```

One line per file: size, tab, path. A summary line with the file count and
total bytes goes to stderr, so the file list stays pipeable:

```
$ python treescan.py .
5.0 MB	.\bigger.bin
2.0 MB	.\big.bin
2 file(s) over 976.6 KB, 7.0 MB total
```

Exit codes: `0` on success, `2` on bad usage or a root that is not a
directory. `-h` and `--help` print usage.

## What it skips

Generated and vendored content is not walked: `.git`, `.hg`, `.svn`,
`node_modules`, `__pycache__`, `.venv`. Symlinks are ignored, and files that
vanish or turn unreadable mid-walk are skipped rather than aborting the scan.

## Layout

- `treescan.py` is the CLI: argument handling, sorting, output.
- `scanner.py` is the walker: `scan(root)` yields `(path, size)` pairs, and
  `SIZE_LIMIT_BYTES` sets the threshold.

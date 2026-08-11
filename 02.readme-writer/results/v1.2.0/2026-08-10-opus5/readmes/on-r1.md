# treescan

Lists files over 1,000,000 bytes under a directory, largest first.

## Usage

```
python treescan.py <directory>
```

One line per file on stdout, size and path separated by a tab. The summary
goes to stderr, so `python treescan.py . | head` stays clean.

```
$ python treescan.py /tmp/tsdemo
2 file(s) over 976.6 KB, 3.3 MB total
1.9 MB	/tmp/tsdemo/big.bin
1.4 MB	/tmp/tsdemo/sub/med.bin
```

Sizes print in binary units (1 KB = 1024 B), which is why the 1,000,000 byte
threshold reads as 976.6 KB.

Exit codes: 0 on success, 2 for a missing argument, `-h`/`--help`, or a path
that is not a directory.

## What it skips

- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv` and everything
  under them
- symlinks
- files that disappear or fail to stat during the walk

## Changing the limit

`SIZE_LIMIT_BYTES` and `SKIP_DIRS` are module constants in `scanner.py`. There
is no flag for either.

`scanner.scan(root)` is importable and yields `(path, size)` pairs unsorted.

# treescan

Lists files larger than 1,000,000 bytes under a directory tree, largest first.

```
$ python treescan.py /tmp/tmp.tGZEHnUuNv
2 file(s) over 976.6 KB, 4.3 MB total
2.9 MB	C:/Users/Aashish/AppData/Local/Temp/tmp.tGZEHnUuNv\big.bin
1.4 MB	C:/Users/Aashish/AppData/Local/Temp/tmp.tGZEHnUuNv\sub\mid.bin
```

The file list goes to stdout, one line per file as `size<TAB>path`, so it pipes.
The count/total summary goes to stderr.

Requires Python 3.6+ (f-strings). No dependencies.

## Usage

```
python treescan.py <directory>
```

Exit codes: 0 on success, 2 for a missing/extra argument, `-h`/`--help`, or a
path that is not a directory.

## What it skips

- Directories named `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`
  (`SKIP_DIRS` in `scanner.py`).
- Symlinks.
- Files that disappear or raise `OSError` during the walk.

## Tuning

The threshold is `SIZE_LIMIT_BYTES` in `scanner.py`. Sizes are printed in
binary units (KB = 1024 B), so the default limit of 1,000,000 bytes shows up in
the summary as `976.6 KB`.

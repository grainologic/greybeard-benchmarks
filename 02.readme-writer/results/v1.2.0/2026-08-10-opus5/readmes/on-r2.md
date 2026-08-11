# treescan

Lists files over 1,000,000 bytes under a directory tree, largest first.

## Usage

```
python treescan.py <directory>
```

```
$ python treescan.py /tmp/tsdemo
2 file(s) over 976.6 KB, 3.5 MB total
2.4 MB	C:/Users/Aashish/AppData/Local/Temp/tsdemo\big.bin
1.1 MB	C:/Users/Aashish/AppData/Local/Temp/tsdemo\sub\mid.bin
```

The file list goes to stdout as `size<TAB>path`, so it pipes. The count and
total go to stderr.

Exit codes: 0 on success, 2 for a missing argument, `-h`/`--help`, or a path
that is not a directory.

## Behaviour

- Symlinks are skipped, so nothing is counted twice and no loop is followed.
- Files that disappear or become unreadable during the walk are skipped.
- These directories are pruned: `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, `.venv`.

## Configuration

Edit `scanner.py`: `SIZE_LIMIT_BYTES` for the threshold, `SKIP_DIRS` for the
pruned directory names. There are no command-line flags.

The summary line reports the limit in binary units, so the default 1,000,000
bytes prints as `976.6 KB`.

## Requirements

Python 3.6 or later (f-strings). Standard library only.

# treescan

Find the big files in a directory tree.

`treescan` walks a directory and lists every file over 1 MB, largest first. It's
meant for the "why is this checkout 4 GB?" moment — point it at a directory and
read the answer off the top of the list.

## Requirements

Python 3 (no third-party dependencies).

## Usage

```
python3 treescan.py <directory>
```

Both files must sit in the same directory, since `treescan.py` imports
`scanner.py` as a plain module. There is no install step; clone and run.

Example:

```
$ python3 treescan.py ~/projects/app
2.9 MB	/home/me/projects/app/assets/sub/huge.bin
1.4 MB	/home/me/projects/app/big.bin
2 file(s) over 976.6 KB, 4.3 MB total
```

The file list goes to stdout, one line per file, as `size<TAB>path`. The summary
goes to stderr, so the list stays clean when you pipe it:

```
$ python3 treescan.py . 2>/dev/null | head -20
$ python3 treescan.py . | cut -f2 | xargs du -sh
```

Because the summary is on a separate stream, it may appear before the file list
in your terminal. That's expected — the two streams are interleaved by the
shell, not ordered by the program.

## What gets skipped

- **Generated and vendored directories**, pruned from the walk entirely:
  `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`. These are slow
  to traverse and rarely hold the file you're hunting for.
- **Symlinks**, so nothing is counted twice and symlink loops can't hang the walk.
- **Files that vanish or turn unreadable mid-walk**, silently. A tree changing
  underneath you produces a shorter report, not a traceback.

## Exit codes

| Code | Meaning |
| ---- | ------- |
| 0 | Scan completed (including when no files exceed the limit) |
| 2 | Wrong number of arguments, `-h`/`--help`, or the path is not a directory |

Note that finding nothing is a success, not an error — an empty stdout with a
`0 file(s) over ...` summary means the tree is clean.

## Configuration

There is none. The threshold and the skip list are constants at the top of
`scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Edit them to change the behavior.

## A note on units

The limit is 1,000,000 bytes (decimal), but sizes are formatted in binary units
(KB = 1024 B). That's why the summary reports the threshold as `976.6 KB` rather
than `1.0 MB`. Sizes above 1 GB keep using GB; there is no TB unit.

## Using it as a library

`scanner.scan(root)` is a generator yielding `(path, size)` tuples in walk order,
unsorted. `treescan.py` is just a sorter and formatter on top of it:

```python
import scanner

for path, size in scanner.scan("/var/log"):
    print(size, path)
```

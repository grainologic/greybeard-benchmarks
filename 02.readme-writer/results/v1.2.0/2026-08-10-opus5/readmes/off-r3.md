# treescan

Find the large files in a directory tree. `treescan` walks a directory, reports
every file over a size threshold (1,000,000 bytes by default), and prints them
largest first.

## Requirements

Python 3.6+. No third-party dependencies.

## Usage

```
treescan.py <directory>
```

```console
$ python treescan.py demo
1.9 MB	demo/big.bin
1.4 MB	demo/sub/med.bin
2 file(s) over 976.6 KB, 3.3 MB total
```

The file list goes to stdout, one line per file as `size<TAB>path`. The summary
line goes to stderr, so the list stays clean when piped:

```console
$ python treescan.py . 2>/dev/null | head -20        # top 20 offenders
$ python treescan.py . | cut -f2 | xargs -d'\n' rm   # careful!
```

Exit status is `0` on success and `2` for a usage error (wrong number of
arguments, `-h`/`--help`, or a path that is not a directory).

## What gets skipped

- **Generated and vendored directories**, pruned entirely rather than walked:
  `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- **Symlinks**, so nothing is counted twice and symlink loops can't hang the
  walk.
- **Files that error out** — deleted mid-walk, permission denied, and so on.
  These are ignored silently rather than aborting the scan.

## Configuration

There are no command-line options. The threshold and the skip list are constants
at the top of `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Edit them to change the behavior.

## Files

| File | Purpose |
| --- | --- |
| `scanner.py` | `scan(root)` generator yielding `(path, size)` for oversized files |
| `treescan.py` | Command-line entry point: sorting, size formatting, output |

`scanner.scan()` is usable on its own:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

It yields results lazily as it walks; `treescan.py` collects them to sort by
size.

## Notes

- Sizes are formatted in binary units (1 KB = 1024 bytes), while the default
  threshold is a round 1,000,000 bytes. That's why the summary line reports the
  limit as `976.6 KB`.
- `GB` is the largest unit used, so a 5 TB file is reported as `5120.0 GB`.
- Sizes come from `os.path.getsize`, i.e. apparent size, not blocks allocated on
  disk. Sparse and compressed files will read larger than the space they
  actually occupy.

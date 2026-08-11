# treescan

Find files larger than a size limit anywhere under a directory tree.

`treescan.py` walks a directory, collects every file bigger than 1&nbsp;MB, and
prints them largest first — one line per file, `size<TAB>path` — so the output
stays pipeable to `cut`, `xargs`, and friends. A human-readable summary goes to
stderr.

## Requirements

- Python 3 (no third-party dependencies)

## Usage

```
python treescan.py <directory>
```

Example:

```
$ python treescan.py ~/src
12.3 MB	/home/me/src/logs/debug.log
2.1 MB	/home/me/src/vendor/big-lib.tar.gz
7 file(s) over 976.6 KB, 19.8 MB total
```

The file list goes to stdout; the summary line goes to stderr.

```
$ python treescan.py ~/src | cut -f2   # paths only
$ python treescan.py ~/src | xargs -d'\n' ls -lh
```

### Exit codes

- `0` — scan completed
- `2` — bad usage or the argument is not a directory

Run `python treescan.py --help` for usage text.

## How it works

`scanner.scan(root)` walks the tree with `os.walk()` and yields `(path, size)`
for every file whose size exceeds the limit.

- **Pruning** — `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and
  `.venv` are skipped entirely. Generated and vendored content is slow to walk
  and its large files are rarely what you're looking for.
- **Symlinks** — ignored (never followed, never reported).
- **Robustness** — files that vanish or become unreadable mid-walk are skipped
  silently instead of aborting the scan.

## Configuration

| Setting | Default | Location |
| --- | --- | --- |
| `SIZE_LIMIT_BYTES` | `1_000_000` | `scanner.py` |
| `SKIP_DIRS` | `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv` | `scanner.py` |

Change the constants in `scanner.py` to raise or lower the threshold or to
prune different directories.

## Project layout

- `treescan.py` — command-line entry point (formatting, sorting, summary)
- `scanner.py` — reusable scanning logic (`scan(root)` generator)

## License

None specified.

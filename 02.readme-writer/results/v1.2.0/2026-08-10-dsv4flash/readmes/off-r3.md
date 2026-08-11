# treescan

A small Python utility that finds the biggest files under a directory tree —
everything over a configurable size limit (1 MB by default), largest first.

## What it does

`treescan.py` walks a directory recursively, skips directories that hold
generated or vendored content, and prints one line per large file:

```
$ python treescan.py /some/project
215.7 MB	/some/project/dist/bundle.js
12.4 MB	/some/project/node_modules/.cache/foo
8.0 MB	/some/project/archive/data.sql
3 file(s) over 976.6 KB, 236.1 MB total
```

It's handy for quick answers like *"what's eating my disk?"* or *"which files
should I add to .gitignore?"*

## Requirements

- Python 3 (standard library only — no dependencies)

## Usage

```
python treescan.py <directory>
```

The file list is printed to **stdout** (one line per file, `size<TAB>path`),
so it can be piped:

```
$ python treescan.py . | head
$ python treescan.py . | cut -f2 | xargs rm   # careful out there
```

The summary line goes to **stderr**, so it doesn't pollute the pipe.

Exit codes: `0` on success, `2` on bad usage or a non-directory argument.

## Behavior

- Only files **larger than the size limit** are listed. The default limit is
  `1_000_000` bytes (`scanner.SIZE_LIMIT_BYTES`).
- Results are sorted by size, largest first.
- Prunes `SKIP_DIRS` — `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`,
  `.venv` — because walking them is slow and their large files are rarely
  what you're looking for.
- Ignores symlinks.
- Tolerates files that vanish or become unreadable mid-walk (they're skipped
  silently).
- Sizes are formatted human-readably (B, KB, MB, GB).

## Library API

`scanner.py` is a small reusable module:

```python
import scanner

for path, size in scanner.scan("."):
    print(size, path)
```

- `scanner.scan(root)` — generator yielding `(path, size)` for every file
  under `root` larger than `scanner.SIZE_LIMIT_BYTES`. Applies all the
  behavior above (skip dirs, no symlinks, error tolerance).
- `scanner.SIZE_LIMIT_BYTES` — the size threshold (default `1_000_000`).
  Override it to change the limit.
- `scanner.SKIP_DIRS` — set of directory names never entered. Override to
  customize.

## Layout

```
scanner.py    Library: directory walk + size filtering
treescan.py   CLI: sorted output, summary on stderr
```

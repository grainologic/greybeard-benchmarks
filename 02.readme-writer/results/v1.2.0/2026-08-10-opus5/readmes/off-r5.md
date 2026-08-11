# treescan

Find the big files in a directory tree.

`treescan` walks a directory and lists every file larger than 1 MB, biggest
first. It is meant for the "why is this checkout 4 GB?" moment — point it at a
repo, a home directory, or a build output folder and see what is actually taking
up the space.

## Requirements

Python 3.6+. No third-party dependencies.

## Usage

```
treescan.py <directory>
```

Example:

```console
$ ./treescan.py ~/projects/myapp
41.2 MB	/home/me/projects/myapp/assets/demo.mov
8.3 MB	/home/me/projects/myapp/dist/bundle.js.map
1.7 MB	/home/me/projects/myapp/data/fixtures.json
3 file(s) over 976.6 KB, 51.2 MB total
```

The file list goes to **stdout**, one file per line as `size<TAB>path`. The
summary goes to **stderr**, so the list stays clean when you pipe it:

```console
$ ./treescan.py . | head -20
$ ./treescan.py . | cut -f2 | xargs ls -l
```

### Exit codes

| Code | Meaning |
| ---- | ------- |
| 0    | Scan completed (even if nothing was found) |
| 2    | Bad usage, `-h`/`--help`, or the argument is not a directory |

## What gets skipped

- **Generated and vendored directories** are pruned entirely — they are slow to
  walk and their contents are rarely what you are hunting for:
  `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- **Symlinks** are ignored, so nothing is counted twice and the walk cannot get
  stuck in a loop.
- **Files that disappear or become unreadable mid-walk** are silently skipped
  rather than aborting the scan.

## Configuration

There are no flags. The two knobs live at the top of `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Note that sizes are reported in binary units (KiB-style divisions by 1024) while
the default limit is 1,000,000 bytes, so the summary line reads
`976.6 KB` rather than `1.0 MB`.

## Using it as a library

`scanner.scan()` is a generator, so it streams results and does not build a list
of the whole tree in memory:

```python
import scanner

for path, size in scanner.scan("/var/log"):
    print(size, path)
```

`treescan.py` is just a sorting-and-formatting front end on top of it.

## Files

- `scanner.py` — the walk: pruning, filtering, and the size threshold.
- `treescan.py` — the CLI: argument handling, sorting, human-readable sizes.

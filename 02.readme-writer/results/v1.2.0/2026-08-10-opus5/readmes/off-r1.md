# treescan

Find the big files in a directory tree.

`treescan` walks a directory and prints every file larger than 1,000,000 bytes,
biggest first. It is meant for the "why is this checkout 4 GB?" moment: point it
at a directory, get a ranked list of the offenders.

## Requirements

Python 3 (no third-party packages).

## Usage

```
treescan.py <directory>
```

```console
$ python treescan.py ~/projects/app
2 file(s) over 976.6 KB, 3.3 MB total
1.9 MB	/home/me/projects/app/big.bin
1.4 MB	/home/me/projects/app/sub/med.bin
```

The file list goes to **stdout**, one line per file as `size<TAB>path`. The
summary line goes to **stderr**, so the list stays clean when you pipe it:

```console
$ python treescan.py . | head -20            # top 20 largest files
$ python treescan.py . 2>/dev/null | cut -f2 # just the paths
```

Printed paths are built from the directory you pass in, so `treescan.py .`
yields relative paths and `treescan.py /abs/dir` yields absolute ones.

On Unix you can mark the script executable and call it directly:

```console
$ chmod +x treescan.py
$ ./treescan.py ~/projects/app
```

## What gets skipped

- **Generated and vendored directories**, pruned entirely rather than walked:
  `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`. These are slow
  to traverse and their large files are rarely the ones you are hunting for.
- **Symlinks**, so nothing is counted twice and link loops cannot trap the walk.
- **Files that error out** — deleted mid-walk, permission denied, and so on.
  They are silently ignored instead of aborting the scan.

## Exit codes

| Code | Meaning |
| ---- | ------- |
| `0`  | Scan completed (including when nothing was over the limit) |
| `2`  | Bad usage: no argument, `-h`/`--help`, or the path is not a directory |

## Configuration

There are no command-line options. The two knobs live at the top of
`scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Edit them to change the threshold or the pruned directories.

Note that the threshold is a round decimal number of bytes while sizes are
displayed in binary units, so the summary renders the default limit as
`976.6 KB`. That is the same 1,000,000 bytes, just formatted with 1024-byte
units.

## Layout

| File | Role |
| ---- | ---- |
| `scanner.py` | `scan(root)` generator yielding `(path, size)` pairs over the limit; the pruning and error-handling rules live here |
| `treescan.py` | Command-line front end: argument checks, sorting, size formatting, summary |

`scanner.py` is importable on its own if you want the raw results:

```python
import scanner

for path, size in scanner.scan("."):
    print(size, path)
```

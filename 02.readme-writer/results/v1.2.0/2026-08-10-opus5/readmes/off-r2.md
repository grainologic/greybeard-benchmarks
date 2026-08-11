# treescan

Find the big files in a directory tree.

`treescan` walks a directory, reports every file over a size threshold
(1,000,000 bytes by default), and prints them largest first. Generated and
vendored directories like `node_modules` and `.git` are skipped, so the output
is limited to files you might actually want to do something about.

## Requirements

Python 3.6+. No third-party dependencies.

## Usage

```
usage: treescan.py <directory>
```

```console
$ python treescan.py ~/projects/myapp
14.2 MB	/home/me/projects/myapp/assets/demo.mp4
3.1 MB	/home/me/projects/myapp/data/dump.sql
1.4 MB	/home/me/projects/myapp/static/bundle.js
3 file(s) over 976.6 KB, 18.7 MB total
```

The file list goes to **stdout**, one file per line as `size<TAB>path`. The
summary line goes to **stderr**, so the listing stays clean when piped:

```console
$ python treescan.py . 2>/dev/null | head -5      # just the top 5 offenders
$ python treescan.py . | cut -f2 | xargs du -sh   # paths only, for further processing
```

On a directory with nothing over the limit, the file list is empty and the
summary reports `0 file(s)`.

## Exit codes

| Code | Meaning                                                       |
| ---- | ------------------------------------------------------------- |
| `0`  | Scan completed (even if no files exceeded the limit)          |
| `2`  | Bad usage — wrong argument count, `-h`/`--help`, or not a directory |

## What gets skipped

* **Pruned directories**, not descended into at all:
  `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`
* **Symlinks**, so nothing is counted twice and symlink loops are not a hazard.
* **Unreadable or vanishing files.** If a file disappears or its size can't be
  read mid-walk, it is silently ignored rather than crashing the scan. This
  makes the tool safe to run against live, actively-changing trees.

## Configuration

There are no flags. The two knobs live at the top of `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Edit them to change the threshold or the ignore list.

> **Note on the reported threshold.** The limit is 1,000,000 bytes (decimal),
> but sizes are formatted using binary units (1 KB = 1024 B). That's why the
> summary line reads `over 976.6 KB` rather than `over 1.0 MB`. The filtering
> is exact; only the label is affected.

## Layout

| File          | Role                                                                |
| ------------- | ------------------------------------------------------------------- |
| `treescan.py` | CLI entry point: argument handling, sorting, formatting, summary.    |
| `scanner.py`  | `scan(root)` generator yielding `(path, size)` tuples, plus config.  |

`scanner` has no dependency on the CLI, so it can be imported directly:

```python
import scanner

for path, size in scanner.scan("/some/dir"):
    print(path, size)
```

`scan()` is a generator and yields in filesystem walk order — sort it yourself
if you need the results ordered, as `treescan.py` does.

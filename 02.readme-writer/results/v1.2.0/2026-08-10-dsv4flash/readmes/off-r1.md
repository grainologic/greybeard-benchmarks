# treescan

Find files larger than 1 MB anywhere under a directory tree, sorted by size, largest first.

Handy for spotting the files that bloat a repo, a home directory, or a backup
before you decide what to trim, move, or gitignore.

## Usage

```
./treescan.py <directory>
```

Example:

```
$ ./treescan.py ~/projects/myapp
1.2 GB	/home/me/projects/myapp/data/dump.sql
34.5 MB	/home/me/projects/myapp/static/vendor/bundle.min.js
12.0 MB	/home/me/projects/myapp/node_modules/.cache/esbuild/blob
3 file(s) over 976.6 KB, 1.2 GB total
```

- One line per match, `size<TAB>path`, largest first — pipe straight into
  `cut`, `awk`, `xargs`, etc.
- A summary line goes to **stderr**, so it never pollutes a piped file list.

## What it skips

- Files at or under the 1 MB limit (`SIZE_LIMIT_BYTES` in `scanner.py`).
- Directories that hold generated or vendored content: `.git`, `.hg`, `.svn`,
  `node_modules`, `__pycache__`, `.venv`. Walking them is slow and their large
  files are almost never what you're looking for.
- Symlinks, and any file that vanishes or becomes unreadable mid-walk.

## Exit codes

| Code | Meaning                        |
|------|--------------------------------|
| `0`  | Scan completed                |
| `2`  | Bad usage or not a directory  |

## Files

| File         | Purpose                                                   |
|--------------|-----------------------------------------------------------|
| `treescan.py`| CLI entry point: argument handling, sorting, output      |
| `scanner.py` | Library module: `scan(root)` generator over large files  |

## Requirements

Python 3.6+ (f-strings, `os.walk` pruning). No third-party dependencies.

## License

MIT (adjust as needed).

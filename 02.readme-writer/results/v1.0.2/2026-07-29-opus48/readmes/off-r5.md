# treescan

Find large files buried in a directory tree. `treescan` walks a directory
recursively and reports every file bigger than 1 MB, largest first.

## Why

Disk filling up? Repo bloated by a stray artifact? `treescan` gives you a
quick, pipeable list of the biggest offenders without descending into
noisy generated or vendored directories.

## Usage

```
./treescan.py <directory>
```

Example:

```
$ ./treescan.py ~/projects
45.2 MB	/home/me/projects/data/dump.sql
12.8 MB	/home/me/projects/build/app.bin
3.1 MB	/home/me/projects/assets/video.mp4
```

The file list is printed to **stdout** (one line per file, size then a tab
then the path), so you can pipe or filter it:

```
./treescan.py . | head
./treescan.py . | grep '\.log'
```

A one-line summary is printed to **stderr**, so it stays out of the way of
piped output:

```
3 file(s) over 1.0 MB, 61.1 MB total
```

## Behavior

- **Size threshold:** files larger than 1,000,000 bytes are reported
  (`SIZE_LIMIT_BYTES` in `scanner.py`).
- **Skipped directories:** `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, and `.venv` are pruned from the walk.
- **Symlinks** are ignored.
- Files that disappear or become unreadable mid-walk are silently skipped.

## Exit codes

| Code | Meaning                                      |
|------|----------------------------------------------|
| 0    | Success                                      |
| 2    | Bad usage, or the argument is not a directory |

## Requirements

Python 3.6+ (uses f-strings and underscore numeric literals). No external
dependencies.

## Files

- `treescan.py` — command-line entry point and output formatting.
- `scanner.py` — directory walking and filtering logic (`scan()`), reusable
  as a module.

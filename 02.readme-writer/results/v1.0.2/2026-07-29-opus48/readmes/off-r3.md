# treescan

Find large files in a directory tree. `treescan` walks a directory and lists
every file larger than 1 MB, sorted from largest to smallest.

## Usage

```
./treescan.py <directory>
```

Example:

```
$ ./treescan.py ~/projects
15.4 MB	/home/me/projects/app/assets/video.mp4
3.2 MB	/home/me/projects/app/data/dump.sql
1.1 MB	/home/me/projects/app/logs/debug.log
```

Each result line is written to **stdout** as `size<TAB>path`, so the output can
be piped or filtered:

```
$ ./treescan.py ~/projects | head -5
```

A summary is written to **stderr** so it does not interfere with the piped file
list:

```
3 file(s) over 1000000 B, 19.7 MB total
```

## Behavior

- Only files larger than the size limit (1 MB) are reported.
- The following directories are pruned during the walk because they usually
  hold generated or vendored content: `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, `.venv`.
- Symlinks are ignored.
- Files that disappear or become unreadable mid-walk are skipped silently.

## Requirements

- Python 3.6+ (uses f-strings and underscore numeric literals).
- No third-party dependencies.

## Files

- `treescan.py` — command-line entry point: argument handling, sorting, and
  output formatting.
- `scanner.py` — the directory walker (`scan`) and configuration
  (`SIZE_LIMIT_BYTES`, `SKIP_DIRS`).

## Configuration

To change the size threshold or the set of skipped directories, edit the
constants at the top of `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

## Exit codes

- `0` — success.
- `2` — no/invalid arguments, `-h`/`--help`, or the path is not a directory.

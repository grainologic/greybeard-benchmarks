# treescan

Find large files in a directory tree. `treescan` walks a directory and lists
every file bigger than 1 MB, sorted largest first — handy for tracking down
what's eating your disk space.

## Requirements

- Python 3.6+

No third-party dependencies.

## Usage

```sh
./treescan.py <directory>
```

or

```sh
python3 treescan.py <directory>
```

### Example

```sh
$ ./treescan.py ~/projects
45.2 MB	/home/user/projects/data/dump.sql
12.8 MB	/home/user/projects/assets/video.mp4
3.1 MB	/home/user/projects/build/bundle.js
3 file(s) over 1.0 MB, 61.1 MB total
```

The file list is printed to **stdout** (one line per file: size, a tab, then
the path), while the summary line goes to **stderr**. This keeps the output
pipeable:

```sh
./treescan.py . | head
```

## Behavior

- **Size limit:** only files larger than 1,000,000 bytes are reported.
- **Sorting:** results are ordered from largest to smallest.
- **Pruned directories:** the following are skipped entirely for speed, since
  they hold generated or vendored content:
  `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`
- **Symlinks** are ignored.
- Files that disappear or become unreadable during the walk are silently
  skipped.

## Exit codes

| Code | Meaning                                      |
|------|----------------------------------------------|
| `0`  | Scan completed successfully                  |
| `2`  | Bad usage, or the argument is not a directory |

## Files

- `treescan.py` — command-line entry point (formatting, argument handling).
- `scanner.py` — directory-walking logic and the `scan()` generator.

## Configuration

The size threshold and skipped directories are defined as constants in
`scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}
```

Edit these to change the cutoff or adjust which directories are pruned.

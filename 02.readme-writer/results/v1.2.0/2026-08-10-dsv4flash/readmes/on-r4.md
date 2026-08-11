# treescan

Lists files larger than 1 MB under a directory tree, largest first.

## Usage

```
python treescan.py <directory>
```

## Output

One line per file on stdout: size then path, tab-separated, largest first.
Sizes are human-readable (`4.2 MB`). A summary goes to stderr, so the file
list stays pipeable:

```
python treescan.py . | grep -i log
```

Exit status is 0 on success, 2 on bad usage or a non-directory argument.

## What it skips

- `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`
- symlinks
- files that vanish or turn unreadable mid-walk

## Layout

- `treescan.py` is the command-line entry point.
- `scanner.py` has the walking logic. `scanner.scan(root)` yields
  `(path, size)` pairs for files over `scanner.SIZE_LIMIT_BYTES`
  (1,000,000 bytes); import it if you need the walk without the CLI.

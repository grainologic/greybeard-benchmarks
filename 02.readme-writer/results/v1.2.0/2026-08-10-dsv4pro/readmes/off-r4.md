# treescan

Find the largest files in a directory tree — fast.

`treescan` walks a directory and lists every file over **1 MB**, sorted largest-first. It deliberately skips common noisy directories (`.git`, `node_modules`, `__pycache__`, `.venv`, etc.) so you see only the files that matter.

## Why?

Ever run `du` or a manual find and spent half the time scrolling past `node_modules`? `treescan` cuts through the noise and tells you exactly which files are chewing up disk space, so you can clean up, investigate, or feed the list into another command.

## Usage

```bash
# Scan the current directory
python treescan.py .

# Scan a specific path
python treescan.py ~/projects/large-repo

# Pipe the file list (summary goes to stderr, so stdout is clean)
python treescan.py . | head -10

# Find only Python files over 1 MB
python treescan.py . | grep '\.py$'
```

### Output

Stdout gets one line per file (human-readable size, tab, path), largest first:

```
12.4 MB	./data/backups/dump-2025.sql
5.2 MB	./assets/textures/world.png
3.1 MB	./dist/bundle.js
```

Stderr gets a one-line summary:

```
3 file(s) over 1000.0 KB, 20.7 MB total
```

## How it works

| File | Role |
|------|------|
| `treescan.py` | CLI entry point — parses arguments, sorts results, formats output |
| `scanner.py` | Core logic — walks the filesystem with `os.walk`, prunes noise directories, yields `(path, size)` tuples for files over the threshold |

### Skipped directories

By default these are excluded from the walk:

`.git` `.hg` `.svn` `node_modules` `__pycache__` `.venv`

Edit `SKIP_DIRS` in `scanner.py` to customize.

### Size threshold

Default is **1,000,000 bytes** (~1 MB). Change `SIZE_LIMIT_BYTES` in `scanner.py` to adjust.

## Requirements

Python 3.6+ (standard library only — no dependencies).

## License

This project is provided as-is. Do what you want with it.

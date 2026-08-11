# treescan

A small command-line tool that finds large files in a directory tree.

It walks a directory recursively and reports every file over a fixed
size limit (1 MB by default), sorted largest first, so you can quickly
spot what's eating up disk space.

## Usage

```
python treescan.py <directory>
```

Example:

```
$ python treescan.py .
15.3 MB	./data/dump.sql
2.1 MB	./build/output.bin
1.2 MB	./assets/video.mp4
3 file(s) over 1.0 MB, 18.6 MB total
```

- The file list (size + path) is printed to **stdout**, one file per line,
  largest first — so it's safe to pipe into other tools.
- A one-line summary (count and total size) is printed to **stderr**,
  keeping stdout clean for piping.

## How it works

The tool is split into two files:

- `scanner.py` — contains the core `scan(root)` generator, which walks
  the directory tree with `os.walk`, skips common noisy/vendored
  directories (`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`,
  `.venv`), ignores symlinks, and yields `(path, size)` for every file
  larger than `SIZE_LIMIT_BYTES` (1,000,000 bytes). Files that vanish
  or become unreadable mid-walk are silently skipped.
- `treescan.py` — the CLI entry point. It validates arguments, calls
  `scanner.scan`, sorts and formats the results, and prints them.

## Options

There are currently no command-line flags beyond the target directory.
To change the size threshold or skipped directories, edit the
`SIZE_LIMIT_BYTES` and `SKIP_DIRS` constants in `scanner.py`.

## Requirements

Python 3, standard library only — no external dependencies.

## Exit codes

- `0` — success
- `2` — invalid usage (missing/extra arguments, or the path is not a
  directory)

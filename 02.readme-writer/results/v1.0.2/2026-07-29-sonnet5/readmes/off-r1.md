# treescan

A small command-line tool to find large files in a directory tree.

`treescan.py` walks a directory recursively and lists every file over
1 MB, sorted from largest to smallest. It skips common noise
directories (`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`,
`.venv`) and ignores symlinks, so results stay focused on real,
regular files worth cleaning up.

## Usage

```sh
python treescan.py <directory>
```

Example:

```sh
$ python treescan.py .
12.4 MB	./data/dump.sql
3.2 MB	./build/output.bin
1.1 MB	./assets/video.mp4
3 file(s) over 1000.0 KB, 16.7 MB total
```

- The file list (size + path, tab-separated) is printed to **stdout**,
  so it can be piped or redirected without picking up the summary line.
- The summary (count and total size) is printed to **stderr**.

## Files

- `treescan.py` — CLI entry point: parses arguments, runs the scan,
  formats and prints output.
- `scanner.py` — Core scanning logic. Exposes `scan(root)`, a generator
  yielding `(path, size)` tuples for every file over the size limit,
  and `SIZE_LIMIT_BYTES`, the threshold (default 1,000,000 bytes).

## Behavior notes

- Files that disappear or become unreadable mid-walk are silently
  skipped rather than raising an error.
- Symlinks are never followed or reported, avoiding duplicate or
  cyclical results.
- Exits with status `2` and a usage message if the argument is missing,
  `-h`/`--help` is passed, or the given path is not a directory.

## Requirements

- Python 3, standard library only — no external dependencies.

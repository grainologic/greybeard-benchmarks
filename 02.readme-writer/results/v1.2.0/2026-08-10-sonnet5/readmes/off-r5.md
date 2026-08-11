# treescan

A small command-line utility that finds large files under a directory tree.

It walks a directory recursively and reports every file bigger than a
configurable size threshold, sorted largest-first — handy for tracking down
what's bloating a repo or a disk before you start deleting things.

## Files

- `treescan.py` — the CLI entry point. Formats and prints results.
- `scanner.py` — the underlying scan logic (`scan()` generator and the
  `SIZE_LIMIT_BYTES` threshold).

## Usage

```sh
python3 treescan.py <directory>
```

Example:

```sh
$ python3 treescan.py .
15.2 MB	./build/output.bin
2.1 MB	./assets/logo.png
1.3 MB	./data/dump.json
3 file(s) over 1000.0 KB, 18.6 MB total
```

- Results are printed to **stdout**, one file per line, formatted as
  `<size>\t<path>`, sorted from largest to smallest.
- A one-line summary (file count and total size) is printed to **stderr**,
  so stdout stays clean and pipeable, e.g.:

  ```sh
  python3 treescan.py . | sort -k1 -h
  ```

- Exit code is `2` if the argument is missing, `-h`/`--help` is passed, or
  the given path isn't a directory. Otherwise it's `0`.

## Behavior notes

- The default size threshold is **1,000,000 bytes** (`SIZE_LIMIT_BYTES` in
  `scanner.py`). Edit that constant to change it.
- The following directories are skipped entirely during the walk:
  `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- Symlinks are ignored (never reported, never followed).
- Files that disappear or become unreadable mid-scan are silently skipped
  rather than raising an error.

## Requirements

Python 3, standard library only — no external dependencies.

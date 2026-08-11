# treescan

Find the fattest files in any directory tree — fast.

`treescan` walks a directory tree and lists every file larger than **1 MB**, sorted largest-first, so you can quickly spot what's hogging your disk. It skips the usual suspects (`.git`, `node_modules`, `__pycache__`, etc.) so you don't waste time on generated or vendored junk.

## Quick start

```bash
python treescan.py /path/to/scan
```

Output (stdout) is one file per line, tab-separated, ready to pipe:

```
4.2 MB   /home/user/project/big_dataset.csv
2.1 MB   /home/user/project/backup.sql
1.3 MB   /home/user/project/assets/hero.jpg
```

A one-line summary goes to **stderr** so it never pollutes your pipe:

```
3 file(s) over 1.0 MB, 7.7 MB total
```

### Pipe it somewhere useful

```bash
# Throw the largest files into a text file for review
python treescan.py ~/ | head -20 > bigfiles.txt

# Find large Python files only
python treescan.py ~/projects | grep '\.py$'
```

## What gets skipped

| Skipped            | Why                                         |
|--------------------|---------------------------------------------|
| `.git`, `.hg`, `.svn` | Version control internals               |
| `node_modules`     | JavaScript dependencies you didn't write    |
| `__pycache__`      | Python bytecode cache                       |
| `.venv`            | Python virtual environments                 |
| Symlinks           | To avoid double-counting and loops          |
| Any file ≤ 1 MB    | Below the threshold, not interesting        |

## Files

| File           | Role                                      |
|----------------|-------------------------------------------|
| `treescan.py`  | CLI entry point — argument parsing, sorting, formatting, and output |
| `scanner.py`   | Library — the `scan()` generator that yields `(path, size)` tuples |

## Tuning the size limit

Open `scanner.py` and change `SIZE_LIMIT_BYTES` to whatever threshold you want. For example, to catch files over 500 KB:

```python
SIZE_LIMIT_BYTES = 500_000
```

## License

Public domain / do whatever you want.

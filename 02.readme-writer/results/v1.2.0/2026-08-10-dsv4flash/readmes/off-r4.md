# treescan

A tiny zero-dependency Python utility that finds the large files in a
directory tree. Given a root directory, it walks the tree and lists every
file larger than a size threshold, largest first.

## Why

Large files are usually the answer to "why is this repo/drive/backup so
big?" — but hunting for them with `find` and `du` is fiddly. `treescan`
gives you the answer in one line:

```
$ treescan .
2.0 MB  .\big.bin
1.0 MB  .\sub\mid.bin
2 file(s) over 976.6 KB, 3.0 MB total
```

## Usage

```
usage: treescan.py <directory>
```

The file list is written to **stdout** (one line per file, `size<TAB>path`,
largest first), so it is pipeable:

```
$ treescan . | head -20          # biggest offenders
$ treescan . | awk '{print $1}'  # sizes only
```

A summary line (file count and total size) is written to **stderr** so it
never pollutes piped output.

## Details

- **Threshold:** files larger than `scanner.SIZE_LIMIT_BYTES` (1,000,000
  bytes by default) are reported. Adjust it at the top of `scanner.py` to
  change the cutoff.
- **Skipped directories:** `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, and `.venv` are pruned from the walk — they hold generated
  or vendored content, are slow to traverse, and their files are rarely what
  you're looking for. Edit `scanner.SKIP_DIRS` to customize.
- **Robustness:** symlinks are ignored, and files that vanish or become
  unreadable mid-walk are skipped silently rather than aborting the scan.
- **Human-readable sizes:** values are formatted as `B`, `KB`, `MB`, or
  `GB` (1024-based) depending on magnitude.

## Exit codes

| Code | Meaning                                    |
|------|--------------------------------------------|
| 0    | Scan completed successfully                |
| 2    | Wrong arguments, `-h`/`--help`, or the given path is not a directory |

## Requirements

- Python 3 (no third-party packages)

## Files

- `treescan.py` — the command-line entry point (argument handling, sorting,
  formatting).
- `scanner.py` — the reusable `scan(root)` generator that walks the tree and
  yields `(path, size)` pairs. Import it directly if you want the walk logic
  without the CLI:

  ```python
  import scanner
  for path, size in scanner.scan("."):
      print(path, size)
  ```

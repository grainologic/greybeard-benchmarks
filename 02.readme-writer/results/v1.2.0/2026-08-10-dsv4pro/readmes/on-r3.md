# treescan

Lists files larger than 1 MB under a directory, largest first.

## Install

```sh
cp scanner.py treescan.py ~/.local/bin/
```

No dependencies beyond Python 3.10+.

## Usage

```sh
treescan.py /some/directory
```

Output (stdout, pipeable):

```
4.2 MB   /some/directory/videos/demo.mp4
1.5 MB   /some/directory/logs/access.log
```

Summary (stderr):

```
2 file(s) over 1.0 MB, 5.7 MB total
```

## What it skips

Directories: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.

Symlinks are ignored. Files that vanish mid-walk are silently skipped.

## Why

`du -h | sort -rh` works for total sizes, but finding individual large files you can delete is a common two-step. This does it in one.

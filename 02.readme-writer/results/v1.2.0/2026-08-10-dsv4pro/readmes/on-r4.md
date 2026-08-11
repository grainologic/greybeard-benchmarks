# treescan

List files larger than 1 MB under a directory tree, largest first.

## Usage

```sh
./treescan.py /some/directory
```

Outputs one file per line (size then path, tab-separated) to stdout; a summary
line to stderr.

## What it skips

Files smaller than 1 MB, symlinks, and these directories:

`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`

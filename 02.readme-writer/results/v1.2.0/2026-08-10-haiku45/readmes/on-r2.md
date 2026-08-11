treescan
========

Finds files larger than 1MB in a directory tree. Lists them by size, largest first.

Usage
-----

    treescan.py <directory>

The output to stdout is one line per file: size then path. The summary goes to stderr so the file list stays pipeable.

Example:

    $ treescan.py .
    150.3 MB  ./archive.tar
    42.5 MB   ./data/dataset.zip
    2 file(s) over 1.0 MB, 192.8 MB total

The tool skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` to avoid slow walks through generated or vendored content. Symlinks are ignored. Files that vanish or become unreadable during the walk are skipped.

Installation
------------

Copy `treescan.py` to your path, or run it directly: `python treescan.py <directory>`.

The module `scanner.py` is required; keep both files together.

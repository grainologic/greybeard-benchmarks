treescan
========

Find files larger than 1MB in a directory tree. Lists files sorted by size, largest first.

Usage
-----

    python treescan.py <directory>

Output shows one line per file with size and path, e.g.:

    1.2 MB  src/vendor/lib.tar
    950.3 KB  data/archive.zip

A summary count goes to stderr so the file list stays pipeable.

Directories skipped: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`

Symlinks are ignored. Files that vanish or become unreadable mid-walk are skipped.

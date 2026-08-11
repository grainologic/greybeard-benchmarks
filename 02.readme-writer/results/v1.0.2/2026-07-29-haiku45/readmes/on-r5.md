# treescan

Find files larger than 1 MB in a directory tree.

## Usage

```
treescan.py <directory>
```

Output is one line per file: size, then path. Files are sorted by size largest first. A summary (file count and total size) goes to stderr so stdout stays pipeable.

## Behavior

- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories.
- Ignores symlinks.
- Handles files that disappear or become unreadable mid-scan gracefully.

## Example

```
$ treescan.py .
15.3 MB ./large-archive.zip
4.2 MB ./data/dump.sql
1.1 MB ./dist/bundle.js

3 file(s) over 1.0 MB, 20.6 MB total
```

# treescan

List files over 1 MB under a directory tree, largest first.

## Usage

```
treescan.py <directory>
```

Output goes to stdout (one file per line, size then path, tab-separated). A summary line goes to stderr so the file list stays pipeable.

## Example

```
$ python treescan.py ~/projects/foo
42.3 MB  /home/me/projects/foo/data/dump.sql
12.1 MB  /home/me/projects/foo/assets/hero.png
1.2 MB   /home/me/projects/foo/logs/debug.log
3 file(s) over 1.0 MB, 55.6 MB total
```

## Skipped directories

`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`

Symlinks and unreadable files are also skipped.

## Why

`find -size +1M -printf '%s\t%p\n' | sort -rn` does the same job. I wrote this because I needed it on Windows where those flags aren't available, and because the skip-directory list encodes the five directories I never want to see files from.

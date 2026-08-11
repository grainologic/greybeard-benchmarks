# treescan

List files over 1 MB under a directory, sorted largest first.

## Usage

```
python treescan.py <directory>
```

Output is one line per oversized file, tab-separated: `size path`. A summary line goes to stderr so the file list stays pipeable.

## What it skips

Files at or under the limit, symlinks, unreadable files. Directories: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.

## Example

```
$ python treescan.py ~/projects/foo
12.3 MB        /home/user/projects/foo/data/dump.sql
2.1 MB /home/user/projects/foo/assets/hero.png
1.5 MB /home/user/projects/foo/vendor/libfoo.a
3 file(s) over 1.0 MB, 15.9 MB total
```

## Files

- `scanner.py`: walk logic, size limit, skip list
- `treescan.py`: CLI, sorting, formatting

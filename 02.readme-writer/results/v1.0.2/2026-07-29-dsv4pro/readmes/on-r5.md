# treescan

List the largest files under a directory tree. A discovery tool for
finding what is eating disk space.

## Usage

```
treescan.py <directory>
```

Output is one line per file larger than 1 MB, tab-separated, largest
first. A one-line summary goes to stderr so the file list stays
pipeable.

```
$ python treescan.py ~/projects
34.2 MB   /home/me/projects/archive.tar.gz
12.1 MB   /home/me/projects/logs/access.log
2.3 MB    /home/me/projects/photos/banner.png
3 file(s) over 1.0 MB, 48.6 MB total
```

## Files

`scanner.py` walks the tree and yields `(path, size)` for files over
the size threshold. It skips `.git`, `node_modules`, `__pycache__`,
`.venv`, and VCS directories. Symlinks and unreadable files are
silently skipped.

`treescan.py` is the CLI entry point. It sorts results by size and
formats them with human-readable units.

## Configuration

Edit `SIZE_LIMIT_BYTES` and `SKIP_DIRS` in `scanner.py`.

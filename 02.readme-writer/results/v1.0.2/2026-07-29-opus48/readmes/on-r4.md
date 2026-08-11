# treescan

List files larger than 1,000,000 bytes under a directory tree, largest first.

## Usage

```
./treescan.py <directory>
```

Each line is size (tab) path, sorted largest first, on stdout. A summary line
(file count and total size) goes to stderr, so the file list stays pipeable:

```
$ ./treescan.py ~/projects
4.2 MB	/home/me/projects/dump.sql
1.1 MB	/home/me/projects/build/app.bin
2 file(s) over 1.0 MB, 5.3 MB total   # stderr
```

## Behaviour

- Prunes `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.
- Skips symlinks and files that vanish or become unreadable during the walk.
- The size limit is `SIZE_LIMIT_BYTES` in `scanner.py`.

Exit code 0 on success, 2 for a missing argument or a path that is not a
directory.

Requires Python 3.6+ (f-strings). No dependencies.

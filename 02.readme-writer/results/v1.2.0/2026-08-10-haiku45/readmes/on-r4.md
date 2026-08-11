## treescan

Find all files over 1 MB in a directory tree.

### Usage

```
treescan.py <directory>
```

Output goes to stdout: one file per line, size first (right-padded), then path. Files are sorted largest first.

A summary (file count, size threshold, total bytes) goes to stderr so the file list stays pipeable to other commands.

### Example

```
$ python treescan.py .
1.2 MB   ./data/archive.tar.gz
1.0 MB   ./docs/video.mp4
2 file(s) over 1.0 MB, 2.2 MB total
```

### Behavior

- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories to avoid slow walks through vendored or generated content.
- Ignores symlinks.
- Tolerates files that disappear or become unreadable mid-walk.
- Size threshold is 1,000,000 bytes; edit `SIZE_LIMIT_BYTES` in `scanner.py` to change it.

### Exit codes

- 0: Success
- 2: Invalid arguments or directory does not exist

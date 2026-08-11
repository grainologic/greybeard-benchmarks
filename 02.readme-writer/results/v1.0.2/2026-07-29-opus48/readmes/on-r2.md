# treescan

List files larger than 1,000,000 bytes under a directory tree, largest first.

## Usage

```
./treescan.py <directory>
```

Each matching file prints as `size<TAB>path` on stdout, largest first. A summary line (file count and total size) goes to stderr, so the file list stays pipeable:

```
$ ./treescan.py ~/Downloads
1.4 GB	/home/me/Downloads/ubuntu.iso
12.0 MB	/home/me/Downloads/report.pdf
2 file(s) over 1.0 MB, 1.4 GB total   # stderr
```

## Behaviour

- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` directories.
- Ignores symlinks.
- Skips files that vanish or become unreadable during the walk.

## Exit codes

- `0`: scan completed.
- `2`: missing argument, `-h`/`--help`, or the argument is not a directory.

## Configuration

The size threshold and skipped directory names are constants (`SIZE_LIMIT_BYTES`, `SKIP_DIRS`) at the top of `scanner.py`. Edit them there.

## Requirements

Python 3.6+ (f-strings). Standard library only.

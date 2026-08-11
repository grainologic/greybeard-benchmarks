# treescan

Find files larger than 1MB in a directory tree.

## Usage

```
./treescan.py <directory>
```

Prints one line per file to stdout, sorted by size (largest first). Format: size, then path.

Summary (count and total size) goes to stderr so the file list stays pipeable.

## Example

```
$ ./treescan.py /path/to/repo
42.3 MB	path/to/repo/video.mp4
8.5 MB	path/to/repo/archive.tar
1.2 MB	path/to/repo/data/cache.db
```

```
3 file(s) over 1.0 MB, 51.9 MB total
```

## Behavior

- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`
- Ignores symlinks
- Continues if a file vanishes or becomes unreadable during scan

## Size limit

Hardcoded to 1,000,000 bytes. Modify `SIZE_LIMIT_BYTES` in `scanner.py` to change.

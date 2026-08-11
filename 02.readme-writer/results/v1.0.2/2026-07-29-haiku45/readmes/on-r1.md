# treescan

List files larger than 1 MB in a directory tree, sorted by size.

## Usage

```
./treescan.py <directory>
```

Output goes to stdout, one file per line in the format `SIZE\tPATH`, largest first.

A summary line goes to stderr so the file list stays pipeable:

```
42 file(s) over 1.0 MB, 256.3 MB total
```

## Example

```
$ ./treescan.py ~/Projects
3.2 GB	/home/user/Projects/data/archive.tar.gz
512.1 MB	/home/user/Projects/vendor/heavy-lib.jar
1.5 MB	/home/user/Projects/build/output.o
42 file(s) over 1.0 MB, 4.1 GB total
```

## What it skips

Walks the directory tree but prunes `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv` to save time. Ignores symlinks and silently skips files that vanish or become unreadable during the walk.

## Size limit

Files must exceed 1,000,000 bytes to be listed. Change `SIZE_LIMIT_BYTES` in `scanner.py` to use a different threshold.

# treescan

List files larger than 1MB in a directory tree, sorted by size.

## Usage

```
./treescan.py <directory>
```

Outputs one line per file: size, then path. Largest first. Summary counts go to stderr so output stays pipeable.

Example:

```
$ ./treescan.py .
5.2 MB  path/to/large_file.bin
1.8 MB  path/to/another_file.iso
1.2 files over 1.0 MB, 7.0 MB total
```

## Behaviour

- Skips `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv` and their contents (slow walk, unwanted results).
- Ignores symlinks.
- Silently skips files that vanish or become unreadable during the walk.

## Files

- `treescan.py`: Command-line entry point.
- `scanner.py`: Core scanner module. Exports `scan(root)` as a generator; use directly in other code.

## Configuration

Change `SIZE_LIMIT_BYTES` in `scanner.py` to adjust the threshold.

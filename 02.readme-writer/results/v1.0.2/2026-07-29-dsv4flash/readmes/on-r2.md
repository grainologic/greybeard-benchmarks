# treescan

List the largest files in a directory tree. Walks the tree, skips
generated and vendored directories, and prints every file over 1 MB
sorted by size, largest first.

## Usage

```
./treescan.py <directory>
```

Output is tab-separated: size then path, one file per line. A summary
line goes to stderr so stdout stays pipeable.

## Example

```
$ ./treescan.py .
158.2 MB  ./data/sample-04.bin
 87.1 MB  ./data/sample-02.bin
 12.5 MB  ./results/map.gpkg
  4 file(s) over 1.0 MB, 261.3 MB total
```

## Files

- `scanner.py` -- walk logic and the 1 MB limit. Yields `(path, size)`
  for every file above the limit.
- `treescan.py` -- CLI entry point. Formats output and prints the
  summary.

## Skipped directories

`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`.

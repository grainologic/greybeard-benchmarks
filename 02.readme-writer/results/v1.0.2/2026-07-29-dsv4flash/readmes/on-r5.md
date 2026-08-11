# treescan

List files larger than 1 MB under a directory tree, largest first.

## Usage

    python treescan.py <directory>

Output is tab-separated: size then path, one file per line. A summary
goes to stderr so the file list stays pipeable.

    $ python treescan.py src
    4.2 MB    src/deps/v8/libv8.a
    1.3 MB    src/assets/hero.png
    2 file(s) over 1.0 MB, 5.5 MB total

    $ python treescan.py src | cut -f2 | xargs -I{} echo rm {}

## How it works

`scanner.scan()` walks the tree with `os.walk()`, skipping `.git`,
`node_modules`, `__pycache__`, `.venv`, and other vendor directories.
Files smaller than 1 MB are never yielded. Symlinks are ignored.
Files that disappear or become unreadable mid-walk are silently
skipped.

`treescan.py` collects all results, sorts them descending by size,
prints each line, and writes the summary to stderr.

## Files

- **scanner.py** -- the walk-and-filter core; importable as a library.
- **treescan.py** -- CLI entry point; calls `scanner.scan()`.

## Size limit

The threshold is `scanner.SIZE_LIMIT_BYTES = 1_000_000` (1 MB). To
change it, edit the constant in `scanner.py`.

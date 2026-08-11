# treescan

List files larger than 1 MB under a directory tree, largest first.

## Usage

```
treescan.py <directory>
```

The file list goes to stdout, one line per file as `size<TAB>path`, so it
stays pipeable. A summary line (file count and total size) goes to stderr.

```
$ treescan.py ~/downloads
2.1 GB	/home/me/downloads/movie.mkv
340.5 MB	/home/me/downloads/dataset.zip
3 file(s) over 1.0 MB, 2.4 GB total
```

## Behaviour

- Skips these directories entirely: `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, `.venv`.
- Ignores symlinks.
- Skips files that vanish or become unreadable mid-walk.

The 1 MB threshold and skip list are set in `scanner.py`
(`SIZE_LIMIT_BYTES`, `SKIP_DIRS`).

## Exit codes

- `0`: scan completed.
- `2`: no directory given, wrong number of arguments, `-h`/`--help`, or the
  argument is not a directory.

## Files

- `treescan.py`: the CLI. Argument handling, sorting, size formatting, output.
- `scanner.py`: the walk. Prunes skip dirs, filters by size.

Requires Python 3.6+ (f-strings and `1_000_000`-style numeric literals). No
dependencies.

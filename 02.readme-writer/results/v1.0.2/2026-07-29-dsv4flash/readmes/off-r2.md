# treescan — Find large files in a directory tree

`treescan` is a small, fast utility for finding files that exceed a size
threshold anywhere under a directory tree. It skips common
generated/vendored directories (`.git`, `node_modules`, etc.) so results
stay relevant, and it outputs files sorted by size (largest first) with
human-readable units.

## Quick start

```bash
python treescan.py /some/directory
```

Sample output:

```
242.0 MB   /some/directory/data/dump.sql
127.3 MB   /some/directory/logs/access.log
  1.2 MB   /some/directory/build/bundle.js
3 file(s) over 1.0 MB, 370.6 MB total
```

The file list is printed to stdout so it can be piped or redirected; the
summary line goes to stderr.

## Installation

No installation required — just clone or copy the two source files
anywhere on `PYTHONPATH` and run `treescan.py`.

```
git clone <repo-url>
cd treescan
python treescan.py <target-dir>
```

## Usage

```
usage: treescan.py <directory>
```

| Argument      | Description                           |
|---------------|---------------------------------------|
| `directory`   | Root directory to scan (required).    |

Return code: `0` on success, `2` on error or if `-h`/`--help` is given.

## Configuration

The size limit and skip-list are currently defined in `scanner.py`:

| Constant          | Default   | Description                                       |
|-------------------|-----------|---------------------------------------------------|
| `SIZE_LIMIT_BYTES`| 1,000,000 | Minimum file size (bytes) to report.               |
| `SKIP_DIRS`       | see below | Directory names that are never walked.             |

**Default skip directories:** `.git`, `.hg`, `.svn`, `node_modules`,
`__pycache__`, `.venv`

## How it works

1. `scanner.scan(root)` walks the tree with `os.walk()`, pruning
   `SKIP_DIRS` in-place so those subtrees are never visited.
2. Symlinks are silently skipped.
3. Files that vanish or become unreadable mid-walk are also skipped
   without raising an error.
4. Each remaining file larger than `SIZE_LIMIT_BYTES` is yielded as a
   `(path, size)` pair.
5. `treescan.py` collects these, sorts them descending by size, formats
   sizes with the `format_size()` helper, and prints one line per file
   plus a summary.

## Project structure

```
.
├── README.md       # This file
├── scanner.py      # Library: tree walker with size filter
└── treescan.py     # CLI entry point
```

## License

MIT

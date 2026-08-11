# treescan

Find the largest files in a directory tree — fast.

`treescan` recursively walks a directory and reports every file larger than **1 MB**, sorted from largest to smallest. Results go to stdout (pipe-friendly), and a summary is printed to stderr.

## Usage

```bash
python treescan.py <directory>
```

### Example

```bash
$ python treescan.py ~/my-project
12.4 MB  /home/user/my-project/vendor/big-blob.dat
3.1 MB   /home/user/my-project/assets/banner.png
1.2 MB   /home/user/my-project/dist/bundle.js
8 file(s) over 1.0 MB, 84.2 MB total
```

Pipe the output directly to another command — the summary won't interfere because it's written to stderr:

```bash
python treescan.py ~/photos | head -n 5
```

## What it skips

To keep scans fast and relevant, these directories are automatically pruned:

- `.git`, `.hg`, `.svn` — version control
- `node_modules` — JavaScript dependencies
- `__pycache__`, `.venv` — Python artifacts

Symlinks are also ignored, and files that disappear or become unreadable mid-scan are silently skipped.

## Files

| File           | Purpose                                          |
|----------------|--------------------------------------------------|
| `treescan.py`  | CLI entry point — argument parsing, sorting, output |
| `scanner.py`   | Core logic — walks the tree and yields oversized files |

## Customizing the size limit

The threshold is defined in `scanner.py`:

```python
SIZE_LIMIT_BYTES = 1_000_000  # 1 MB
```

Change this value to adjust the cutoff.

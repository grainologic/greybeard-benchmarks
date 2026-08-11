# treescan

List files larger than 1 MB under a directory, sorted largest first.

## Usage

```
python treescan.py <directory>
```

Output goes to stdout (one line per file, tab-separated size and path), summary goes to stderr.

## Files

| File | Role |
|------|------|
| `scanner.py` | `scan(root)` generator, yields `(path, size)` for files over the limit |
| `treescan.py` | CLI wrapper, sorts and formats output |

## Configure

Edit `SIZE_LIMIT_BYTES` and `SKIP_DIRS` in `scanner.py`.

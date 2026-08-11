# treescan

Find files larger than 1 MB in a directory tree. Outputs results sorted by size, largest first. Skips `.git`, `node_modules`, `__pycache__`, and other common non-source directories.

## Usage

```
treescan.py <directory>
```

Outputs one line per file: formatted size, then path. A summary count and total size go to stderr, leaving stdout pipeable to other tools.

## Output

```
1.5 MB  ./path/to/large.bin
0.8 MB  ./path/to/archive.zip
```

## Skip List

Walks around these directories (slow to traverse, not usually the target):

- `.git`, `.hg`, `.svn` (version control)
- `node_modules` (npm)
- `__pycache__`, `.venv` (Python)

Ignores symlinks. Continues safely if files vanish or become unreadable mid-walk.

## Size Limit

Set `SIZE_LIMIT_BYTES` in `scanner.py` to change the threshold. Default is 1 MB.

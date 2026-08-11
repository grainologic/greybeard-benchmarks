# treescan

Find files larger than 1 MB under a directory tree, sorted largest-first.

Works by walking the filesystem with `os.walk`, skipping directories that
never contain source-of-interest files (`.git`, `node_modules`, `__pycache__`,
`.venv`, etc.), and reporting every file whose size exceeds the threshold.

## Usage

```bash
./treescan.py <directory>
```

Output is one `<size>\t<path>` pair per line on stdout, largest file first.
A one-line summary (count and total size) goes to stderr, so the file list
stays pipeable:

```bash
# Find the top 10 space hogs in ~/projects
./treescan.py ~/projects | head -10

# Sum only .log files
./treescan.py /var/log | grep '\.log$'
```

## Configuring the size threshold

Edit `SIZE_LIMIT_BYTES` at the top of `scanner.py` (default: 1 MB).

## Skipped directories

`scanner.SKIP_DIRS` controls which directory names are pruned from the
walk. The default set is:

`.git`  `.hg`  `.svn`  `node_modules`  `__pycache__`  `.venv`

Add or remove entries in `scanner.py` as needed.

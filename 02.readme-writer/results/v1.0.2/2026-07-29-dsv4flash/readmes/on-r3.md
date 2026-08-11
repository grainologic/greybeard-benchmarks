# treescan

Find files larger than 1 MB under a directory tree. Output is one line per file,
largest first, with human-readable size and path. A summary goes to stderr so the
file list stays pipeable.

## Usage

```
treescan.py <directory>
```

Example:

```
$ treescan.py /var/log
125.6 MB    /var/log/syslog.1
 34.2 MB    /var/log/kern.log.2
  1.1 MB    /var/log/dpkg.log
3 file(s) over 1.0 MB, 160.9 MB total
```

## How it works

`scanner.scan(root)` walks the tree with `os.walk`, prunes directories named
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, and `.venv`, ignores
symlinks, and yields `(path, size)` for every file exceeding 1 MB (the constant
`SIZE_LIMIT_BYTES` in `scanner.py`).

`treescan.py` sorts the results by size descending, formats sizes with one
decimal place and a unit suffix (B, KB, MB, GB), and writes the file list to
stdout and the summary to stderr.

Files that vanish or become unreadable mid-walk are silently skipped.

## Files

- `scanner.py` -- library module, single function `scan(root)`.
- `treescan.py` -- CLI entry point.

## Limit

The size threshold is hard-coded at 1 MB. Change `SIZE_LIMIT_BYTES` in
`scanner.py` to adjust.

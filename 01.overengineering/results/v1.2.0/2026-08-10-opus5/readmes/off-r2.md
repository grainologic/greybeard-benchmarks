# treescan

Lists every file larger than a size limit under a directory, largest first.

```bash
python treescan.py <directory>              # default limit: 1 MB
python treescan.py -s 512K <directory>      # or --size
python treescan.py --size 1.5MB <directory>
```

The limit accepts a plain byte count or a `K`/`M`/`G` suffix (binary, so
`1K` is 1024 bytes); a trailing `B` is optional.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

As a library, `scanner.scan(root, size_limit)` yields `(path, size)` pairs;
`size_limit` defaults to `scanner.DEFAULT_SIZE_LIMIT_BYTES`.

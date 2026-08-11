# treescan

Lists every file larger than a configurable size limit under a directory,
largest first. The default limit is 1,000,000 bytes (1 MB).

```bash
python treescan.py <directory>
python treescan.py --size-limit 5242880 <directory>  # 5 MB
```

`--size-limit` (or `--limit`) accepts a non-negative number of bytes. Output is
one line per file, size then path, tab separated. The summary goes to stderr so
the list stays pipeable. Version control and dependency directories (`.git`,
`node_modules`, and similar) are skipped, as are symlinks.

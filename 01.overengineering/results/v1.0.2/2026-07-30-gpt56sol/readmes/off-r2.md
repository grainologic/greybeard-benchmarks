# treescan

Lists every file larger than a configured size under a directory, largest first.
The default limit is 1,000,000 bytes.

```bash
python treescan.py [--limit SIZE] <directory>
```

`SIZE` can be a byte count or use a `K`, `M`, or `G` suffix (for example,
`--limit 500K` or `--limit 1.5GiB`). Units use powers of 1024.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

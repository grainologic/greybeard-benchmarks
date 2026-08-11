# treescan

Lists every file larger than 1 MB under a directory, largest first.

```bash
python treescan.py <directory> [--size-limit 5MB]
```

`--size-limit` accepts a plain byte count or a suffix like `500K`, `5MB`, `1G` (default: 1 MB).

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

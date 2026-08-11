# treescan

Lists every file larger than a configurable size limit under a directory,
largest first.

```bash
python treescan.py <directory>            # default limit: 1 MB
python treescan.py --limit 500KB <dir>    # any size, e.g. 500KB, 2G, 123456
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

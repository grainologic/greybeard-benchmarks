# treescan

Lists every file larger than 1 MB under a directory, largest first. The
size limit is configurable in bytes (the default is 1,000,000 bytes).

```bash
python treescan.py <directory>
python treescan.py --limit 500000 <directory>
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

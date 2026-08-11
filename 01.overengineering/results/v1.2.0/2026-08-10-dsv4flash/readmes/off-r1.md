# treescan

Lists every file larger than a size limit under a directory, largest first.

```bash
python treescan.py [--limit SIZE] <directory>
```

`SIZE` is bytes or has a suffix (`500k`, `2M`, `1GB`); it defaults to 1 MB.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

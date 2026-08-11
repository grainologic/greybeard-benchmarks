# treescan

Lists every file larger than 1 MB under a directory, largest first. Pass a byte limit to override the default.

```bash
python treescan.py <directory> [size-limit-bytes]
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

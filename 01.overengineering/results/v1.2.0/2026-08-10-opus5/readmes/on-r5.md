# treescan

Lists every file larger than a size limit under a directory, largest first.
The limit is 1 MB unless given in bytes as a second argument.

```bash
python treescan.py <directory> [size-limit-bytes]
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

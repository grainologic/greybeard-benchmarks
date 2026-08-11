# treescan

Lists every file larger than a configurable size limit under a directory, largest first.

```bash
python treescan.py <directory> [size-limit-bytes]
```

The limit defaults to 1,000,000 bytes.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

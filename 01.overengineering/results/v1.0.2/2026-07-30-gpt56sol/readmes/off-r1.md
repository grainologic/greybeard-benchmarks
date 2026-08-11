# treescan

Lists every file larger than a configurable size limit under a directory, largest first. The limit defaults to 1,000,000 bytes (1 MB).

```bash
python treescan.py <directory>
python treescan.py --limit 500000 <directory>
```

`--limit` (also available as `-l` or `--size-limit`) is specified in bytes.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

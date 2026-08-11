# treescan

Lists every file larger than 1 MB under a directory, largest first.

```bash
python treescan.py <directory>
python treescan.py --limit 500000 <directory>
```

The default size limit is 1,000,000 bytes. Use `--limit` (or `-l`) to set a
custom minimum size in bytes.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

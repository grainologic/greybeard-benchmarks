# treescan

Lists every file larger than a configurable size under a directory, largest first.
The default limit is 1,000,000 bytes.

```bash
python treescan.py [--limit BYTES] <directory>
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

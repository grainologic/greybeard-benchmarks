# treescan

Lists every file larger than a size threshold under a directory, largest first.

```bash
python treescan.py [-s BYTES] <directory>
```

Defaults to 1 MB. `-s` takes raw bytes (e.g. `-s 500000` for ~500 KB).

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

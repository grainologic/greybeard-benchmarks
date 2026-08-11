# treescan

Lists every file larger than a configurable size limit under a directory, largest first. The default limit is 1 MB.

```bash
python treescan.py <directory>
python treescan.py --limit 10MB <directory>
```

The limit is interpreted as bytes when it has no suffix. Decimal units (`KB`, `MB`, and `GB`) and binary units (`KiB`, `MiB`, and `GiB`) are supported.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

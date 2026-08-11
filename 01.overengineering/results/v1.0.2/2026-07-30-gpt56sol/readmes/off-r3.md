# treescan

Lists files larger than a configurable size under a directory, largest first. The default limit is 1 MB.

```bash
python treescan.py <directory>
python treescan.py --limit 500KB <directory>
python treescan.py --limit 2MiB <directory>
```

`--limit` (or `-l`) accepts a byte count or a value suffixed with `KB`, `MB`, `GB`, `KiB`, `MiB`, or `GiB`. Decimal units use powers of 1000 and binary units use powers of 1024.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

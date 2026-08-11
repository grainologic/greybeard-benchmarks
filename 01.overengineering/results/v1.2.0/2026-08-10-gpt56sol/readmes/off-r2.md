# treescan

Lists every file larger than a configurable size under a directory, largest first. The default limit is 1 MB.

```bash
python treescan.py <directory>
python treescan.py --limit 25MB <directory>
```

`--limit` (or `-l`) accepts a byte count or a value with a `B`, `KB`, `MB`, `GB`, `KiB`, `MiB`, or `GiB` suffix.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

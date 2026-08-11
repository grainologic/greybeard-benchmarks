# treescan

Lists every file larger than a configurable size under a directory, largest first. The default limit is 1,000,000 bytes.

```bash
python treescan.py <directory>
python treescan.py --limit 10MB <directory>
```

`--limit` (or `-l`) accepts a byte count or a case-insensitive `K`/`KB`/`KiB`, `M`/`MB`/`MiB`, or `G`/`GB`/`GiB` suffix. Suffixes use powers of 1024.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

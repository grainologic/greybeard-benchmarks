# treescan

Lists every file larger than a configurable size limit under a directory, largest first.

```bash
python treescan.py <directory> [-s SIZE]
```

`-s`, `--size` accepts raw bytes or human-readable suffixes: `500K`, `2M`, `1.5G` (case-insensitive; `KB`/`MB`/`GB` also work). Default: 1 MB.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

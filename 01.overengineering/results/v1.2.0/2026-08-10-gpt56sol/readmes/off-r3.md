# treescan

Lists every file larger than a configurable size limit under a directory,
largest first. The limit defaults to 1 MB.

```bash
python treescan.py <directory>
python treescan.py --limit 10MB <directory>
```

`--limit` (also available as `--size-limit`) accepts a byte count or a value
with a decimal unit (`KB`, `MB`, `GB`) or binary unit (`KiB`, `MiB`, `GiB`).

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

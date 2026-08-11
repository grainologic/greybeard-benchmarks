# treescan

Lists every file larger than a size limit (1 MB by default) under a directory, largest first.

```bash
python treescan.py <directory>
python treescan.py --size-limit 10MB <directory>
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

Use `-s`/`--size-limit` to override the default 1 MB threshold. Accepts plain byte counts or suffixes such as `K`, `KB`, `M`, `MB`, `G`, `GB` (e.g. `500000`, `10K`, `5MB`).

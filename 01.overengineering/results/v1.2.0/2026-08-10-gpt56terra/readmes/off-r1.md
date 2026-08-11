# treescan

Lists every file larger than a configurable limit (1 MB by default) under a directory, largest first.

```bash
python treescan.py <directory>
python treescan.py --size-limit 500KB <directory>
```

Use `--size-limit` (or `-s`) to set the minimum size. Bare values are bytes;
`B`, `KB`, `MB`, and `GB` suffixes are also accepted.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

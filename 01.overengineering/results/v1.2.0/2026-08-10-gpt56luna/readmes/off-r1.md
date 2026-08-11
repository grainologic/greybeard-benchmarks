# treescan

Lists every file larger than 1 MB under a directory, largest first. The size
limit can be overridden with `--limit` (or `-l`). Values are bytes by default,
or can use the binary suffixes `B`, `KB`, `MB`, or `GB`.

```bash
python treescan.py <directory>
python treescan.py --limit 10MB <directory>
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

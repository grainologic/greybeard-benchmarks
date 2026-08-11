# treescan

Lists every file larger than a configurable size limit under a directory,
largest first. The default limit is 1,000,000 bytes.

```bash
python treescan.py <directory>
python treescan.py --limit 10MB <directory>
```

The limit can be a byte count or use a `KB`, `MB`, or `GB` suffix (binary
multiples); `--size-limit` and `-l` are aliases for `--limit`.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

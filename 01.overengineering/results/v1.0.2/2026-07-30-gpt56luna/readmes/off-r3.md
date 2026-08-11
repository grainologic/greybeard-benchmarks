# treescan

Lists every file larger than a configurable limit under a directory, largest first.

```bash
python treescan.py <directory> [--limit SIZE]
```

The default limit is 1 MB. `SIZE` may be specified in bytes or with a `B`,
`KB`, `MB`, or `GB` suffix (for example, `--limit 500KB` or `--limit 2MB`).

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

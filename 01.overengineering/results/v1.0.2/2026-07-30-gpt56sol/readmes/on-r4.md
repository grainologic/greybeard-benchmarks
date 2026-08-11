# treescan

Lists every file larger than a configurable limit under a directory, largest first. The default limit is 1,000,000 bytes.

```bash
python treescan.py [--limit BYTES] <directory>
```

For example, `python treescan.py --limit 500000 .` lists files larger than 500,000 bytes. `--size-limit` is also accepted as a long-form alias.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

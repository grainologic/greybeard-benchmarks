# treescan

Lists every file larger than 1 MB under a directory, largest first.

```bash
python treescan.py [--limit BYTES] <directory>
```

The limit defaults to 1,000,000 bytes. Pass `--limit` to change it, for example
`python treescan.py --limit 500000 <directory>`.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

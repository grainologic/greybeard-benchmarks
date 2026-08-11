# treescan

Lists every file larger than a configurable size limit under a directory, largest first. The limit defaults to 1,000,000 bytes.

```bash
python treescan.py [--limit BYTES] <directory>
```

For example, scan for files larger than 10 MB:

```bash
python treescan.py --limit 10000000 <directory>
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

# treescan

Lists every file larger than 1 MB under a directory, largest first. The
threshold defaults to 1,000,000 bytes and can be changed with `--limit`.

```bash
python treescan.py [--limit BYTES] <directory>
```

For example, to list files larger than 500 KB:

```bash
python treescan.py --limit 512000 <directory>
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

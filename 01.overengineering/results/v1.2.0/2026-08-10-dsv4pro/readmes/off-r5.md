# treescan

Lists all files larger than the specified size under a directory, largest first.

```bash
python treescan.py <directory> [-s SIZE]
```

The default size limit is 1 MB. Use `-s`/`--size` to change it (e.g. `-s 500KB`, `-s 2MB`, `-s 1GB`).

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

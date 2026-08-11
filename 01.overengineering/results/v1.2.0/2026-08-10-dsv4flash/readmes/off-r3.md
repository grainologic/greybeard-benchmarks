# treescan

Lists every file larger than a size limit under a directory, largest first.

The limit defaults to 1 MB and can be changed with `--min-size`, which accepts
plain bytes or a K/M/G/T/P suffix:

```bash
python treescan.py <directory>
python treescan.py --min-size 500K <directory>
python treescan.py --min-size 2M <directory>
```

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

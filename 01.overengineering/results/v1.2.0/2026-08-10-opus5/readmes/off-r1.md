# treescan

Lists every file larger than a size limit under a directory, largest first.

```bash
python treescan.py <directory>
python treescan.py --limit 100K <directory>
```

The limit defaults to 1 MB and is set with `-l` / `--limit`. A bare number is
bytes; the `K`, `M`, `G`, and `T` suffixes are binary multiples (`K` = 1024), so
`512K`, `1.5MB`, and `2G` all work.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

# treescan

Lists every file larger than a size limit (1 MB by default) under a directory, largest first.

```bash
python treescan.py <directory>
python treescan.py --min-size 10MB <directory>
```

`-m` / `--min-size` sets the limit. A bare number is bytes; the `K`, `M`, `G`, and `T` suffixes (optionally followed by `B`) are binary multiples, so `1KB` is 1024 bytes. Fractions are allowed: `--min-size 1.5G`.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

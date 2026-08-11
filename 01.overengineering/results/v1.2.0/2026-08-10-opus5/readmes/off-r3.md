# treescan

Lists every file larger than a size limit under a directory, largest first.
The limit defaults to 1 MB.

```bash
python treescan.py <directory>
python treescan.py --min-size 10MB <directory>
python treescan.py --min-size=500K <directory>
TREESCAN_MIN_SIZE=10MB python treescan.py <directory>
```

Sizes accept a plain byte count or a `K`/`M`/`G` suffix (`KB`, `MB`, `GB`
work too, and fractions like `2.5MB` are fine). `--min-size` wins over
`TREESCAN_MIN_SIZE`.

Output is one line per file, size then path, tab separated. The summary goes to stderr so the list stays pipeable. Version control and dependency directories (`.git`, `node_modules`, and similar) are skipped, as are symlinks.

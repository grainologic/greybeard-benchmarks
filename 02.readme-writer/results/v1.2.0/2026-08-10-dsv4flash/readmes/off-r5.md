# treescan

Find the largest files in a directory tree. `treescan.py` walks a directory
recursively and prints every file larger than 1 MB, largest first, with a
human-readable size on each line. A summary is written to stderr so the file
list stays pipeable.

## Usage

```
python treescan.py <directory>
```

Example:

```
$ python treescan.py .
3.0 MB	./data/big.bin
2.0 MB	./data/sub/big2.bin
1.2 MB	./logs/app.log
2 file(s) over 976.6 KB, 6.2 MB total
```

The file list goes to stdout (one `SIZE<TAB>PATH` line per file), and the
summary goes to stderr, so you can safely pipe or redirect the list:

```
$ python treescan.py . | cut -f2 | xargs rm
```

## Behavior

- **Size limit**: files over `1 MB` (1,000,000 bytes) are reported.
- **Ordering**: results are sorted largest first.
- **Skipped directories**: `.git`, `.hg`, `.svn`, `node_modules`,
  `__pycache__`, and `.venv` are pruned from the walk. These hold generated or
  vendored content; walking them is slow and their large files are never the
  ones anyone is looking for.
- **Symlinks** are ignored.
- Files that vanish or become unreadable mid-walk are skipped silently.

## Exit codes

- `0` — success (even if no large files were found)
- `2` — usage error (missing argument or the path is not a directory)

Run `treescan.py --help` (or `-h`) for the usage message.

## Library

The directory walk lives in `scanner.py` so it can be reused without the CLI:

```python
import scanner

for path, size in scanner.scan("."):
    print(path, size)
```

`scanner.scan(root)` is a generator that yields `(path, size)` for every file
under `root` larger than `scanner.SIZE_LIMIT_BYTES`. It applies the same
pruning rules, symlink handling, and error tolerance as the CLI.

Tunables:

- `scanner.SIZE_LIMIT_BYTES` — the threshold for reporting a file.
- `scanner.SKIP_DIRS` — directory names pruned from the walk.

## Requirements

Python 3 only; no third-party dependencies.

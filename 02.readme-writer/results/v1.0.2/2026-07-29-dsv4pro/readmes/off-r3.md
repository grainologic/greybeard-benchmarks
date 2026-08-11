# treescan

Find the fattest files hiding in your directory tree.

## What it does

`treescan` walks a directory and lists every file over **1 MB**, sorted largest-first. It skips the usual noise — `.git`, `node_modules`, `__pycache__`, `.venv`, and a few others — so you only see files that matter. Symlinks are ignored. Files that disappear or become unreadable mid-walk are silently skipped.

The file list goes to stdout, making it pipe-friendly. A one-line summary (count + total size) goes to stderr.

## Installation

No dependencies beyond Python 3.

```bash
# make the script executable
chmod +x treescan.py
```

Optionally symlink it somewhere on your PATH:

```bash
ln -s "$(pwd)/treescan.py" ~/.local/bin/treescan
```

## Usage

```bash
python treescan.py <directory>
# or if executable:
./treescan.py <directory>
```

### Example

```bash
$ ./treescan.py ~/projects/myapp
12.3 MB  /home/me/projects/myapp/assets/videos/demo.mp4
5.2 MB   /home/me/projects/myapp/dist/bundle.js
1.8 MB   /home/me/projects/myapp/data/archive.sqlite

3 file(s) over 1.0 MB, 19.3 MB total
```

### Piping

Because the summary goes to stderr, the file list stays clean:

```bash
./treescan.py ~/photos | head -n 10           # top 10 largest
./treescan.py ~/photos > big-files.txt         # save the list
./treescan.py ~/photos | awk '{print $NF}'     # paths only
```

## Customising the size limit

To change the 1 MB threshold, edit the `SIZE_LIMIT_BYTES` constant at the top of `scanner.py`. For example, to catch files over 500 KB:

```python
SIZE_LIMIT_BYTES = 500_000
```

## Customising skipped directories

Edit the `SKIP_DIRS` set in `scanner.py`. Add any directory name you want the walker to prune:

```python
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "target"}
```

## Files

| File          | Purpose                                          |
|---------------|--------------------------------------------------|
| `treescan.py` | CLI entry point — parses args, formats, prints   |
| `scanner.py`  | Library — `os.walk` loop, filtering, yield logic |

## License

MIT

# treescan

Lists files larger than 1 MB under a directory, largest first. Pipeable output, summary to stderr.

```
$ treescan.py ~/projects
12.3 MB	/home/user/projects/video-processing/sample.mov
4.2 MB	/home/user/projects/video-processing/large.json
2.1 MB	/home/user/projects/notes/screenshot.png
8 file(s) over 1.0 MB, 22.1 MB total
```

## Usage

```
treescan.py <directory>
```

Output is `size<TAB>path`, one file per line, sorted largest first. The summary line writes to stderr so the file list pipes cleanly.

Files larger than 1,000,000 bytes are reported. Directories skipped: `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`. Symlinks are ignored. Files that become unreadable during the walk are silently skipped.

Exit code 0 on success (including when no large files are found), 2 on usage errors.

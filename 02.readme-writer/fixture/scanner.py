import os

SIZE_LIMIT_BYTES = 1_000_000

# Directories that hold generated or vendored content; walking them is
# slow and their large files are never the ones anyone is looking for.
SKIP_DIRS = {".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv"}


def scan(root):
    """Yield (path, size) for every file under root larger than the limit.

    Prunes SKIP_DIRS, ignores symlinks, and skips files that vanish or
    turn unreadable mid-walk.
    """
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = os.path.join(dirpath, name)
            try:
                if os.path.islink(path):
                    continue
                size = os.path.getsize(path)
            except OSError:
                continue
            if size > SIZE_LIMIT_BYTES:
                yield path, size

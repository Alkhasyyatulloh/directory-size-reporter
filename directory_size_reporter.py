import argparse, os
from collections import defaultdict
def human(n):
    for unit in ("B","KB","MB","GB","TB"):
        if n < 1024 or unit == "TB": return f"{n:.1f} {unit}" if unit != "B" else f"{int(n)} B"
        n /= 1024
def scan(root):
    files, by_ext = [], defaultdict(int)
    for dirpath, _, names in os.walk(root):
        for name in names:
            path = os.path.join(dirpath, name)
            try: size = os.path.getsize(path)
            except OSError: continue
            files.append((size, path))
            by_ext[os.path.splitext(name)[1].lower() or "(none)"] += size
    files.sort(reverse=True)
    return {"total": sum(s for s, _ in files), "count": len(files), "largest": files, "by_ext": dict(by_ext)}
def main(argv=None):
    p = argparse.ArgumentParser(description="Report directory size")
    p.add_argument("path", nargs="?", default="."); p.add_argument("--top", type=int, default=10)
    a = p.parse_args(argv)
    r = scan(a.path)
    print(f"{r['count']} files, total {human(r['total'])}")
    for size, path in r["largest"][:a.top]: print(f"{human(size):>10}  {path}")
    return 0
if __name__ == "__main__": raise SystemExit(main())

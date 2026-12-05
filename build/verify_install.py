# -*- coding: utf-8 -*-
"""Verify the skill is installed in both DSH skill roots with identical content."""
import sys, os, json, hashlib

for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass

ROOTS = [r"D:\DSH NEXT\Harness\dsh-home\skills\ecom-content-arsenal",
         r"C:\Users\c\.dsh\skills\ecom-content-arsenal"]
SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ecom-content-arsenal")


def tree_hash(root):
    if not os.path.isdir(root):
        return None, 0
    h = hashlib.sha256()
    n = 0
    for base, dirs, files in os.walk(root):
        dirs.sort()
        for f in sorted(files):
            p = os.path.join(base, f)
            rel = os.path.relpath(p, root).replace("\\", "/")
            h.update(rel.encode("utf-8"))
            h.update(open(p, "rb").read())
            n += 1
    return h.hexdigest(), n


def md_check(root):
    p = os.path.join(root, "SKILL.md")
    if not os.path.exists(p):
        return False
    t = open(p, encoding="utf-8").read()
    return t.startswith("---") and "name: ecom-content-arsenal" in t[:400]


src_h, src_n = tree_hash(SRC)
print(f"source: files={src_n} hash={src_h[:16] if src_h else 'NO-SOURCE'}")
all_ok = src_h is not None
for r in ROOTS:
    h, n = tree_hash(r)
    match = (h == src_h)
    fm = md_check(r)
    print(f"install {r}: exists={h is not None} files={n} mirror={'PASS' if match else 'FAIL'} frontmatter={'PASS' if fm else 'FAIL'}")
    all_ok = all_ok and h is not None and match and fm
print("VERDICT:", "INSTALL=PASS, FRONTMATTER=PASS, MIRROR=PASS" if all_ok else "INSTALL=FAIL")
sys.exit(0 if all_ok else 1)

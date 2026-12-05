# -*- coding: utf-8 -*-
import sys, os, json, glob
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass
RAW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "corpus", "raw")
for f in sorted(glob.glob(os.path.join(RAW, "*.json"))):
    r = json.load(open(f, encoding="utf-8"))
    if not r.get("files"):
        errs = r.get("errors", [])[:2]
        print(f"{r['repo']:<48} status={r.get('status')} tree={r.get('tree_total')} errs={errs}")

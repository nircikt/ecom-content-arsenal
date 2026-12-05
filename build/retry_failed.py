# -*- coding: utf-8 -*-
"""Single-threaded retry for repos with no content; overwrites failed cache."""
import sys, os, json, glob, time
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass

LEARNED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(LEARNED, "corpus", "raw")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_corpus as fc

failed = []
for f in sorted(glob.glob(os.path.join(RAW, "*.json"))):
    r = json.load(open(f, encoding="utf-8"))
    if not r.get("files"):
        failed.append(r["repo"])

print(f"retrying {len(failed)} repos (single thread, 1.5s gap)", flush=True)
ok = 0
for repo in failed:
    dest = os.path.join(RAW, repo.replace("/", "__") + ".json")
    try: os.remove(dest)
    except Exception: pass
    try:
        res = fc.process(repo)
        r = json.load(open(dest, encoding="utf-8"))
        if r.get("files"): ok += 1
        print(f"  {repo}: {res} files={len(r.get('files',[]))} errs={r.get('errors',[])[:1]}", flush=True)
    except Exception as e:
        print(f"  {repo}: EXC {e}", flush=True)
    time.sleep(1.5)
print(f"RETRY_DONE ok={ok}/{len(failed)}", flush=True)

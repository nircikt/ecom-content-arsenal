# -*- coding: utf-8 -*-
import sys, os, json
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass

LEARNED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUNT = os.path.dirname(LEARNED)
RAW = os.path.join(LEARNED, "corpus", "raw")
repos = [x["repo"] for x in json.load(open(os.path.join(HUNT, "repos_in_md.json"), encoding="utf-8"))]
files = [f for f in os.listdir(RAW) if f.endswith(".json")]
ok = failed = nofiles = 0
failed_names = []
for f in files:
    r = json.load(open(os.path.join(RAW, f), encoding="utf-8"))
    if r.get("status") == "ok" and r.get("files"): ok += 1
    else:
        failed += 1
        failed_names.append(r.get("repo"))
missing = [r for r in repos if not os.path.exists(os.path.join(RAW, r.replace("/", "__") + ".json"))]
print(f"repos={len(repos)} files={len(files)} ok={ok} failed={failed} missing={len(missing)}")
print("missing:", missing[:20])
print("failed:", failed_names[:20])
manifest = os.path.join(LEARNED, "corpus", "manifest.json")
print("manifest_done:", json.load(open(manifest, encoding="utf-8")).get("done") if os.path.exists(manifest) else False)
passed = (len(files) == len(repos)) and ok >= 120 and len(missing) == 0
print("VERDICT:", "PASS" if passed else "FAIL")
sys.exit(0 if passed else 1)

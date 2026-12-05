# -*- coding: utf-8 -*-
import sys, os, json
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass

LEARNED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KDIR = os.path.join(LEARNED, "knowledge")
cards = [json.loads(l) for l in open(os.path.join(KDIR, "cards.jsonl"), encoding="utf-8") if l.strip()]
idx = [json.loads(l) for l in open(os.path.join(KDIR, "skills_index.jsonl"), encoding="utf-8") if l.strip()]
keys = [e["canonical_key"] for e in idx]
dup_keys = [k for k in set(keys) if keys.count(k) > 1]
card_repos = [c["repo"] for c in cards]
dup_cards = [r for r in set(card_repos) if card_repos.count(r) > 1]
all_sources = set(s for e in idx for s in e["sources"])
unmapped = [c["repo"] for c in cards if c["repo"] not in all_sources]
print(f"cards={len(cards)} topics={len(idx)} dup_keys={len(dup_keys)} dup_cards={len(dup_cards)} unmapped={len(unmapped)}")
print("dup_keys:", dup_keys[:10])
print("unmapped:", unmapped[:10])
passed = len(cards) >= 120 and len(idx) >= 15 and not dup_keys and not dup_cards and not unmapped
print("VERDICT:", "PASS" if passed else "FAIL")
sys.exit(0 if passed else 1)

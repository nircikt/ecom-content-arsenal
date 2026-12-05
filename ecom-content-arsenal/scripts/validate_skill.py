# -*- coding: utf-8 -*-
"""Validate the assembled skill package: frontmatter, required files, index integrity."""
import sys, os, json

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # ecom-content-arsenal
md = open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8").read()
ok = True


def check(label, cond, detail=""):
    global ok
    print(f"[{'OK' if cond else 'FAIL'}] {label} {detail}")
    if not cond:
        ok = False


check("frontmatter", md.startswith("---") and "\nname:" in md[:400] and "\ndescription:" in md[:400])
check("name", "name: ecom-content-arsenal" in md[:400])
check("body length", len(md) > 4000, f"({len(md)} chars)")

for rel in ["resources/repo-index.jsonl", "resources/cards.jsonl", "resources/skills-index.jsonl",
            "resources/categories.md", "resources/workflows.md"]:
    p = os.path.join(SKILL, rel)
    check(f"file {rel}", os.path.exists(p) and os.path.getsize(p) > 100,
          f"({os.path.getsize(p)} B)" if os.path.exists(p) else "")

idx_path = os.path.join(SKILL, "resources", "skills-index.jsonl")
if os.path.exists(idx_path):
    idx = [json.loads(l) for l in open(idx_path, encoding="utf-8") if l.strip()]
    keys = [e["canonical_key"] for e in idx]
    check("index keys unique", len(keys) == len(set(keys)), f"({len(keys)} keys)")
    check("index size", len(idx) >= 15, f"({len(idx)} topics)")

cards_path = os.path.join(SKILL, "resources", "cards.jsonl")
if os.path.exists(cards_path):
    cards = [json.loads(l) for l in open(cards_path, encoding="utf-8") if l.strip()]
    check("cards count", len(cards) >= 120, f"({len(cards)} cards)")
    fields = {"repo", "status", "category", "description", "topics", "source_urls"}
    check("cards fields", all(fields.issubset(c.keys()) for c in cards))

print("VERDICT:", "全部 PASS" if ok else "有 FAIL")
sys.exit(0 if ok else 1)

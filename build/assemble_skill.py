# -*- coding: utf-8 -*-
"""Assemble the final skill package from knowledge cards + index."""
import sys, os, json, shutil, datetime

for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass

LEARNED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KDIR = os.path.join(LEARNED, "knowledge")
SKILL = os.path.join(LEARNED, "ecom-content-arsenal")
RES = os.path.join(SKILL, "resources")
os.makedirs(RES, exist_ok=True)

cards = [json.loads(l) for l in open(os.path.join(KDIR, "cards.jsonl"), encoding="utf-8") if l.strip()]
idx = [json.loads(l) for l in open(os.path.join(KDIR, "skills-index.jsonl"), encoding="utf-8") if l.strip()]
ok_cards = [c for c in cards if c.get("status") == "ok" and c.get("files_ok") is not False]
# note: cards status is corpus-level; count those with usage or description
usable = [c for c in cards if c.get("description") or c.get("usage_examples")]

# 1) copy compact indexes into skill resources (strip huge content)
with open(os.path.join(RES, "cards.jsonl"), "w", encoding="utf-8") as f:
    for c in cards:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")
with open(os.path.join(RES, "skills-index.jsonl"), "w", encoding="utf-8") as f:
    for e in idx:
        f.write(json.dumps(e, ensure_ascii=False) + "\n")

# compact repo index: repo, stars, cat, topics, status, license, pushed
with open(os.path.join(RES, "repo-index.jsonl"), "w", encoding="utf-8") as f:
    for c in sorted(cards, key=lambda x: -(x.get("stars") or 0)):
        f.write(json.dumps({"repo": c["repo"], "stars": c.get("stars"), "category": c.get("category"),
                            "topics": c.get("topics", []), "status": c.get("status"),
                            "license": c.get("license"), "pushed": c.get("pushed_at"),
                            "desc": (c.get("description") or "")[:180]}, ensure_ascii=False) + "\n")

# 2) categories.md — human-readable index by job role
cat_names = {
    "quickstart": "最短路径", "foundation": "通用底座", "design": "美工/平面设计",
    "ecommerce": "电商/跨境", "video": "视频剪辑/短视频", "newmedia": "新媒体运营",
    "xiaohongshu": "小红书", "douyin": "抖音", "ads": "抖音投手/投放",
    "marketplace": "平台/采集散件", "recipe": "开箱配方", "caution": "选型避坑", "other": "其他",
}
lines = ["# 仓库分类索引（按岗位）", "", f"共 {len(cards)} 个仓库，其中 {len(usable)} 个有可用内容。", ""]
for cat in sorted(cat_names):
    group = [c for c in cards if c.get("category") == cat]
    if not group: continue
    group.sort(key=lambda x: -(x.get("stars") or 0))
    lines += [f"## {cat_names[cat]}（{len(group)}）", ""]
    for c in group:
        stars = c.get("stars") or 0
        topics = ",".join(c.get("topics", [])[:3])
        lines.append(f"- **{c['repo']}** ★{stars} · {c.get('status')} · `{topics}` — {(c.get('description') or '')[:110]}")
    lines.append("")
open(os.path.join(RES, "categories.md"), "w", encoding="utf-8").write("\n".join(lines))

# 3) workflows.md — per-topic playbook generated from index sources
order = ["visual-design", "uiux-design", "prompt-library", "de-ai-writing", "skill-framework", "skill-index",
         "ecom-visual", "ecom-research", "cross-border", "ecom-ops", "video-edit", "capcut-draft",
         "short-video", "motion-graphics", "subtitle-dubbing", "digital-human", "video-production",
         "content-ops", "trend-research", "social-research", "multi-publish", "knowledge-ingest",
         "xiaohongshu", "douyin", "live-recorder", "compliance", "ads-buying", "ads-optimization",
         "copywriting", "data-collection", "mcp-integration", "workflow-automation"]
byname = {e["canonical_key"]: e for e in idx}
wlines = ["# 主题 → 仓库速查（已按 canonical key 去重）", ""]
for k in order + [e["canonical_key"] for e in idx if e["canonical_key"] not in order]:
    if k not in byname: continue
    e = byname[k]
    srcs = e["sources"]
    wlines += [f"## {e['label']} (`{k}`)", f"来源仓库 {len(srcs)} 个：", ""]
    for s in srcs[:20]:
        wlines.append(f"- `{s}`")
    if len(srcs) > 20:
        wlines.append(f"- …… 其余 {len(srcs)-20} 个见 skills-index.jsonl")
    wlines.append("")
open(os.path.join(RES, "workflows.md"), "w", encoding="utf-8").write("\n".join(wlines))

# 4) provenance
prov = {"generated_at": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),
        "source_md": "skills-hunt/电商技能仓库总览-2026-12-02.md",
        "repos_total": len(cards), "repos_usable": len(usable),
        "topics": len(idx), "cards": len(cards)}
json.dump(prov, open(os.path.join(RES, "provenance.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"assembled: cards={len(cards)} usable={len(usable)} topics={len(idx)} skill={SKILL}")

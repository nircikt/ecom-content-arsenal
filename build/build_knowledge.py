# -*- coding: utf-8 -*-
"""Turn corpus/raw/*.json into knowledge/cards.jsonl + skills_index.jsonl (deduped)."""
import sys, os, json, re

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

LEARNED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUNT = os.path.dirname(LEARNED)
RAW = os.path.join(LEARNED, "corpus", "raw")
KDIR = os.path.join(LEARNED, "knowledge")
os.makedirs(KDIR, exist_ok=True)

repos_meta = {x["repo"]: x["sections"] for x in json.load(open(os.path.join(HUNT, "repos_in_md.json"), encoding="utf-8"))}

SEC_CAT = {
    "0": "quickstart", "1": "foundation", "2": "design", "3": "ecommerce", "4": "video",
    "5": "newmedia", "6": "xiaohongshu", "7": "douyin", "8": "ads", "9": "marketplace",
    "11": "recipe", "12": "caution",
}


def category(sections):
    for s in sections:
        m = re.match(r"(\d+)\.", s)
        if m:
            return SEC_CAT.get(m.group(1), "other")
    return "other"


# canonical skill topics: keyword -> (key, label, category)
TOPICS = [
    (["海报", "poster", "封面", "cover", "视觉设计", "graphic design", "版式", "排版", "banner", "图片生成", "生图", "image gen", "design skill", "平面设计"], "visual-design", "视觉设计/海报封面", "design"),
    (["ui/ux", "ui ux", "figma", "界面", "交互设计", "landing page", "网页设计", "原型"], "uiux-design", "UI/UX 与界面设计", "design"),
    (["提示词", "prompt", "咒语", "prompt library", "ai绘画"], "prompt-library", "提示词库/模板", "foundation"),
    (["humanizer", "去ai", "ai味", "甲方", "human writing"], "de-ai-writing", "去 AI 味文案", "foundation"),
    (["skill框架", "agent skill", "skill framework", "superpowers", "方法论", "agent skills 规范"], "skill-framework", "技能框架/规范", "foundation"),
    (["awesome", "索引", "精选", "curated list", "a curated list"], "skill-index", "技能索引仓库", "foundation"),
    (["电商视觉", "主图", "详情页", "pdp", "listing", "商品图", "电商文案", "电商视觉文案"], "ecom-visual", "电商主图/详情页/Listing", "ecommerce"),
    (["选品", "product research", "竞品", "competitor", "定价", "pricing", "市场调研"], "ecom-research", "选品/竞品/定价分析", "ecommerce"),
    (["amazon", "亚马逊", "跨境", "shopify", "tiktok shop", "etsy", "1688", "sealeap", "sorftime"], "cross-border", "跨境电商/Amazon/Shopify", "ecommerce"),
    (["erp", "妙手", "评价", "review", "客服", "订单", "供应链", "inventory", "库存"], "ecom-ops", "电商后台运营/评价/ERP", "ecommerce"),
    (["ffmpeg", "剪辑", "video edit", "裁剪", "混剪", "video editor", "音视频处理"], "video-edit", "FFmpeg/视频剪辑", "video"),
    (["剪映", "capcut", "jianying", "草稿"], "capcut-draft", "剪映/CapCut 草稿自动化", "video"),
    (["短视频", "short video", "reel", "shorts", "批量出片", "带货视频", "ugc", "clip", "切片"], "short-video", "短视频批量生成/切片", "video"),
    (["remotion", "motion graphic", "动效", "动画", "镜头", "shot", "cine"], "motion-graphics", "动效/镜头/代码生成视频", "video"),
    (["字幕", "subtitle", "caption", "srt", "转写", "transcript", "配音", "dubbing", "tts", "翻译"], "subtitle-dubbing", "字幕/转写/配音/翻译", "video"),
    (["数字人", "digital human", "avatar", "口播", "koubo"], "digital-human", "数字人/口播视频", "video"),
    (["视频生产", "video production", "openmontage", "制片"], "video-production", "视频生产系统", "video"),
    (["内容运营", "自媒体", "content ops", "content workflow", "选题", "发布", "复盘"], "content-ops", "内容运营闭环", "newmedia"),
    (["热点", "hotspot", "trend", "热榜", "情报", "daily digest"], "trend-research", "热点/趋势/情报监控", "newmedia"),
    (["社媒研究", "social research", "social media", "outlier", "竞品拆解", "广告库"], "social-research", "社媒研究/爆款拆解", "newmedia"),
    (["多平台", "multi-platform", "auto upload", "social-auto-upload", "分发"], "multi-publish", "多平台自动发布", "newmedia"),
    (["知识库", "knowledge base", "采集", "collector", "clip", "剪藏", "转文字"], "knowledge-ingest", "内容采集/知识库", "newmedia"),
    (["小红书", "xiaohongshu", "rednote", "xhs", "red"], "xiaohongshu", "小红书运营", "xiaohongshu"),
    (["抖音", "douyin", "tiktok"], "douyin", "抖音运营", "douyin"),
    (["直播", "live recorder", "录播"], "live-recorder", "直播录制", "douyin"),
    (["敏感词", "sensitive", "违禁词", "合规"], "compliance", "合规/敏感词检测", "newmedia"),
    (["投放", "广告", "advertising", "ads", "paid", "千川", "巨量", "oceanengine", "facebook ads", "google ads", "media buy", "roi", "买量"], "ads-buying", "广告投放/千川/巨量", "ads"),
    (["广告审计", "audit", "优化", "wastage", "低效", "checkup"], "ads-optimization", "广告审计/优化/减亏", "ads"),
    (["落地页", "landing page", "copywriting", "文案", "文案系统", "销售文案", "direct response"], "copywriting", "转化文案/落地页", "ads"),
    (["采集", "crawler", "爬虫", "scraper", "scrape", "download", "下载", "无水印", "get data", "mcp-cn-commerce", "经营数据"], "data-collection", "数据采集/爬虫/MCP", "marketplace"),
    (["mcp server", "mcp ", "agent-reach", "浏览器自动化", "browser automation"], "mcp-integration", "MCP/浏览器集成", "foundation"),
    (["n8n", "工作流", "自动化工作流", "workflow automation"], "workflow-automation", "工作流自动化/n8n", "foundation"),
]

STOP = {"the", "and", "for", "with", "a", "of", "to", "in"}


def match_topics(text):
    t = text.lower()
    hits = []
    for kws, key, label, cat in TOPICS:
        for kw in kws:
            if kw.lower() in t:
                hits.append((key, label, cat))
                break
    return hits


def build():
    cards, index = [], {}
    files = sorted([f for f in os.listdir(RAW) if f.endswith(".json")])
    for fn in files:
        rec = json.load(open(os.path.join(RAW, fn), encoding="utf-8"))
        repo = rec["repo"]
        secs = repos_meta.get(repo, rec.get("sections", []))
        meta = rec.get("meta", {})
        desc = meta.get("description") or ""
        files_txt = "\n".join(f.get("content", "")[:1500] for f in rec.get("files", [])[:4])
        combined = f"{repo} {desc} {files_txt}"
        topics = match_topics(combined)
        if not topics:
            topics = [("other", "其他/未分类", category(secs))]
        caps = []
        for f in rec.get("files", []):
            p = f["path"].lower()
            if p.startswith("readme"):
                continue
            if p.endswith("skill.md"):
                caps.append(f"skill:{p}")
        capabilities = [desc[:220]] if desc else []
        usage = []
        for f in rec.get("files", []):
            c = f.get("content", "")
            for line in c.splitlines():
                l = line.strip()
                if re.search(r"(npm install|pip install|uv |docker |docker compose|magpie plugin add|claude|codex|git clone|npx )", l, re.I) and 6 < len(l) < 160:
                    usage.append(l[:150])
            if len(usage) >= 8:
                break
        card = {
            "repo": repo,
            "status": rec.get("status"),
            "category": category(secs),
            "sections": secs,
            "stars": meta.get("stars"),
            "license": meta.get("license"),
            "pushed_at": meta.get("pushed_at"),
            "description": desc,
            "skill_files": [f["path"] for f in rec.get("files", []) if f["path"].lower().endswith("skill.md")],
            "capabilities": capabilities,
            "usage_examples": list(dict.fromkeys(usage))[:8],
            "topics": [t[0] for t in topics],
            "limitations": rec.get("errors", [])[:3],
            "source_urls": [f"https://github.com/{repo}"] + [f"https://github.com/{repo}/blob/{meta.get('default_branch','main')}/{f['path']}" for f in rec.get("files", [])[:4]],
        }
        cards.append(card)
        for key, label, cat in topics:
            if key not in index:
                index[key] = {"canonical_key": key, "label": label, "category": cat, "sources": [], "source_descriptions": []}
            index[key]["sources"].append(repo)
            index[key]["source_descriptions"].append(f"{repo}: {desc[:140]}")

    out_cards = os.path.join(KDIR, "cards.jsonl")
    with open(out_cards, "w", encoding="utf-8") as f:
        for c in cards:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    out_idx = os.path.join(KDIR, "skills-index.jsonl")
    with open(out_idx, "w", encoding="utf-8") as f:
        for k in sorted(index):
            e = index[k]
            e["sources"] = sorted(set(e["sources"]))
            e["source_descriptions"] = list(dict.fromkeys(e["source_descriptions"]))[:12]
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    print(f"cards={len(cards)} topics={len(index)}")
    print("top topics:", sorted(((k, len(v["sources"])) for k, v in index.items()), key=lambda x: -x[1])[:12])


if __name__ == "__main__":
    build()

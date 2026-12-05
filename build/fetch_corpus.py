# -*- coding: utf-8 -*-
"""Fetch real content for every repo listed in repos_in_md.json.
For each repo: gh api metadata + recursive tree, then raw.githubusercontent.com
for README / SKILL.md / skills/**/SKILL.md files. Resumable: skip existing raw/<repo>.json.
"""
import sys, os, json, subprocess, time, urllib.request, urllib.error

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

D = os.path.dirname(os.path.abspath(__file__))                       # .../skills-hunt/learned/build
LEARNED = os.path.dirname(D)                                          # .../skills-hunt/learned
HUNT = os.path.dirname(LEARNED)                                       # .../skills-hunt
RAW = os.path.join(LEARNED, "corpus", "raw")
os.makedirs(RAW, exist_ok=True)
GH = r"C:\Program Files\GitHub CLI\gh.exe"

repos = [x["repo"] for x in json.load(open(os.path.join(HUNT, "repos_in_md.json"), encoding="utf-8"))]


def gh_api(path, jq=None):
    args = [GH, "api", path]
    if jq:
        args += ["--jq", jq]
    p = subprocess.run(args, capture_output=True, encoding="utf-8", errors="replace", timeout=60)
    return p.returncode, (p.stdout or "").strip(), (p.stderr or "").strip()


def raw_get(repo, branch, path):
    url = f"https://raw.githubusercontent.com/{repo}/{branch}/{path}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "skill-harvester/1.0"})
        r = urllib.request.urlopen(req, timeout=25)
        data = r.read().decode("utf-8", errors="replace")
        return data[:8000], None
    except Exception as e:
        return None, f"{type(e).__name__}: {str(e)[:100]}"


def pick_files(tree_paths):
    """Select which markdown files to fetch (capped)."""
    readmes = [p for p in tree_paths if p.lower().startswith("readme") and p.lower().endswith((".md", ".mdx"))]
    skill_root = [p for p in tree_paths if p.lower() in ("skill.md", "skill_en.md", "skill.zh.md", "skill.en.md")]
    skill_nested = [p for p in tree_paths if p.lower().endswith("/skill.md") and p.lower().startswith("skills/")]
    # prefer English/Chinese README, cap 3
    chosen = sorted(readmes, key=lambda p: (0 if p.lower() == "readme.md" else 1, len(p)))[:3]
    chosen += skill_root[:3]
    chosen += skill_nested[:12]
    # de-dup, keep order
    seen, out = set(), []
    for p in chosen:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return out[:18]


def process(repo):
    dest = os.path.join(RAW, repo.replace("/", "__") + ".json")
    if os.path.exists(dest):
        return "skip"
    rec = {"repo": repo, "status": "ok", "meta": {}, "tree_total": 0, "files": [], "errors": []}

    meta_jq = ('{full_name:.full_name, description:.description, stars:.stargazers_count, '
               'default_branch:.default_branch, pushed_at:.pushed_at, license:.license.spdx_id, '
               'topics:.topics, archived:.archived, language:.language}')
    rc, out, err = gh_api(f"repos/{repo}", meta_jq)
    if rc != 0 or not out:
        rec["status"] = "failed"
        rec["errors"].append(f"meta: {err[:160]}")
        json.dump(rec, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return "failed"
    try:
        m = json.loads(out)
        rec["meta"] = {"full_name": m.get("full_name"), "description": m.get("description") or "",
                       "stars": m.get("stars"), "default_branch": m.get("default_branch") or "main",
                       "pushed_at": (m.get("pushed_at") or "")[:10], "license": m.get("license"),
                       "topics": m.get("topics") or [], "archived": m.get("archived"),
                       "language": m.get("language")}
    except Exception as e:
        rec["errors"].append(f"meta parse: {e}")

    branch = rec["meta"].get("default_branch") or "main"
    rc, out, err = gh_api(f"repos/{repo}/git/trees/{branch}?recursive=1", '[.tree[].path]')
    paths = []
    if rc == 0 and out:
        try:
            parsed = json.loads(out)
            paths = parsed if isinstance(parsed, list) else [out]
        except Exception:
            paths = [l.strip().strip('"') for l in out.split("\n") if l.strip()]
    else:
        rec["errors"].append(f"tree: {err[:120]}")

    rec["tree_total"] = len(paths)
    chosen = pick_files(paths)
    rec["selected_files"] = chosen
    for p in chosen:
        content, e = raw_get(repo, branch, p)
        if content is not None:
            rec["files"].append({"path": p, "chars": len(content), "content": content})
        else:
            rec["errors"].append(f"raw {p}: {e}")

    if not rec["files"] and rec["tree_total"] == 0:
        rec["status"] = "failed"

    json.dump(rec, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return "ok" if rec["files"] else "nofiles"


if __name__ == "__main__":
    # shard support: argv = [shard_index, shard_total] (0-based)
    shard_i = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    shard_n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    my_repos = repos[shard_i::shard_n]
    counts = {"ok": 0, "failed": 0, "skip": 0, "nofiles": 0}
    for i, repo in enumerate(my_repos, 1):
        try:
            r = process(repo)
        except Exception as e:
            r = "failed"
        counts[r] = counts.get(r, 0) + 1
        if i % 10 == 0 or i == len(my_repos):
            print(f"[shard {shard_i}/{shard_n}] [{i}/{len(my_repos)}] {counts}", flush=True)
        time.sleep(0.25)
    # per-shard completion marker; main writes consolidated manifest
    marker = os.path.join(LEARNED, "corpus", f"shard_{shard_i}_done.json")
    json.dump({"shard": shard_i, "total": shard_n, "assigned": len(my_repos), "counts": counts, "done": True},
              open(marker, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"SHARD_DONE {shard_i}/{shard_n}", counts, flush=True)

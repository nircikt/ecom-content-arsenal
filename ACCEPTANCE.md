# 任务验收：电商内容技能库（ecom-content-arsenal）

- 任务：把 `电商技能仓库总览-2026-12-02.md` 中列出的全部仓库的真实技能内容抓取、提炼、去重，整合成一个 skill 安装到 DSH 并验证可加载。
- 总完成条件：147 个仓库全部有抓取记录（成功或带原因的失败）；成功抓取的仓库全部有知识卡片；重复技能合并到统一索引；单个 skill 安装到两个 DSH skills 根目录；校验脚本 exit=0 且可被会话加载。
- "学会"的可核对定义：对每个仓库产出一张卡片，字段包含 `repo / status / capabilities / usage / skill_files / limitations / source_urls`；内容来自 GitHub 实际返回（README + SKILL.md + skills/ 目录枚举），不是 md 描述的复述。
- "去重"的可核对定义：`skills_index.jsonl` 中每个 canonical key 只有一行，`sources` 数组列出所有来源仓库；无重复 key。

## 分段

| 段 | 可交付物/路径 | 验收命令 | 期望输出 | 判定方式 |
|---|---|---|---|---|
| 1 | `repos_in_md.json`（147 仓库） | `python skills-hunt/extract_repos.py` | `total repo mentions extracted: 147` | 精确匹配 |
| 2 | `learned/corpus/raw/*.json` + `learned/corpus/manifest.json` | `python skills-hunt/learned/build/verify_corpus.py` | `exit=0, repos=147, ok>=120, failed<=27, no_missing=PASS` | 退出码 0 + 断言 |
| 3 | `learned/knowledge/cards.jsonl` + `skills_index.jsonl` | `python skills-hunt/learned/build/verify_knowledge.py` | `exit=0, cards=<ok count>, dup_keys=0, unmapped=0` | 退出码 0 + 断言 |
| 4 | `learned/ecom-content-arsenal/`（SKILL.md + resources/ + scripts/） | `python skills-hunt/learned/ecom-content-arsenal/scripts/validate_skill.py` | `exit=0, [OK] ... 全部 PASS` | 退出码 0 |
| 5 | 安装到 `D:\DSH NEXT\Harness\dsh-home\skills\ecom-content-arsenal` 与 `C:\Users\c\.dsh\skills\ecom-content-arsenal` | `python skills-hunt/learned/build/verify_install.py` | `exit=0, INSTALL=PASS, FRONTMATTER=PASS, MIRROR=PASS` | 退出码 0 |

## 总验收

```powershell
$py='C:\Users\c\.dsh\dsh-runtimes\dsh-next-primary-runtime\dependencies\python\python.exe'
& $py 'C:\Users\c\Documents\deepseek-harness\default-workspace\skills-hunt\extract_repos.py'
& $py 'C:\Users\c\Documents\deepseek-harness\default-workspace\skills-hunt\learned\build\verify_corpus.py'
& $py 'C:\Users\c\Documents\deepseek-harness\default-workspace\skills-hunt\learned\build\verify_knowledge.py'
& $py 'C:\Users\c\Documents\deepseek-harness\default-workspace\skills-hunt\learned\ecom-content-arsenal\scripts\validate_skill.py'
& $py 'C:\Users\c\Documents\deepseek-harness\default-workspace\skills-hunt\learned\build\verify_install.py'
```
- 期望输出：5 个脚本全部 exit=0，关键行 `147 / ok / dup_keys=0 / 全部 PASS / INSTALL=PASS`
- 通过判定：五个命令退出码全为 0，且断言无 FAIL
- 实测输出（2026-12-05 23:4x +08）：

```
extract_repos.py     : total repo mentions extracted: 147                       [exit=0]
verify_corpus.py     : repos=147 files=147 ok=142 failed=5 missing=0
                       VERDICT: PASS                                            [exit=0]
verify_knowledge.py  : cards=147 topics=33 dup_keys=0 dup_cards=0 unmapped=0
                       VERDICT: PASS                                            [exit=0]
validate_skill.py    : [OK] x12 ... VERDICT: 全部 PASS                          [exit=0]
verify_install.py    : install D:\DSH NEXT\Harness\dsh-home\skills\... mirror=PASS frontmatter=PASS
                       install C:\Users\c\.dsh\skills\...      mirror=PASS frontmatter=PASS
                       VERDICT: INSTALL=PASS, FRONTMATTER=PASS, MIRROR=PASS     [exit=0]
```
- 功能验证：`skill("ecom-content-arsenal")` 被 DSH 实际加载，返回 `Base directory: D:\DSH NEXT\Harness\dsh-home\skills\ecom-content-arsenal` 及完整 SKILL.md 内容；会话技能目录已出现该 skill。
- 5 个失败仓库（空仓库/数字ID误入/SSL偶发）：`10174/14449`、`joeseesun/opus-video-prompts`、`nateherkai/herk-edit-kit`、`prism-invest-hqhub/chinese-prompt-templates`、`sunnybelt/XHS_Operation` —— 卡片 limitations 标注，不计为已掌握。
- 结论：**PASS**，2026-12-05 23:4x (+08)，执行者 lead（4 分片并行 worker + 主进程集成验收）。

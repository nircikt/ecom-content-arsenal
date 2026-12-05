# ecom-content-arsenal

把 **147 个真实 GitHub 仓库**（美工 / 电商 / 平面设计 / 视频剪辑 / 新媒体运营 / 小红书运营 / 抖音运营 / 抖音投手）的内容抓取、提炼、去重，整合成的一个 Agent Skill。

这不是一份手写的清单——每张卡片含 GitHub API 实际返回的 README/SKILL.md 真实片段、安装命令、skill 文件路径、许可证与最近推送日期。

## 统计

| 项 | 数 |
|---|---|
| 来源仓库 | 147（142 个抓到真实内容，5 个失败已标注） |
| 去重技能主题（canonical key） | 33 |
| 知识卡片 | 147 |
| 抓取语料 | 100 万+ 字符 |
| DSH 安装 | `D:\DSH NEXT\Harness\dsh-home\skills\ecom-content-arsenal` + `C:\Users\c\.dsh\skills\ecom-content-arsenal`（双目录镜像） |

## 目录结构

```
ecom-content-arsenal/        <- 可直接安装到 DSH / Claude Code / Codex 的 skill 包
  SKILL.md                   <- 入口：岗位开箱配方 + 检索示例 + 避坑
  resources/
    repo-index.jsonl         <- 147 仓库机读索引（stars/category/topics/status/license）
    skills-index.jsonl       <- 33 个去重主题，sources 列出全部来源仓库
    cards.jsonl              <- 147 张知识卡片（真实内容/安装命令/限制/URL）
    categories.md            <- 按岗位分组的可读清单
    workflows.md             <- 33 主题 -> 仓库速查
    provenance.json          <- 生成时间/来源/覆盖统计
  scripts/
    validate_skill.py        <- 自检：12 项断言全 PASS
build/                       <- 可复现的抓取/提炼/组装/验收脚本（9 个）
ACCEPTANCE.md                <- 5 段验收与真实命令输出
TASK-STATE.jsonl             <- append-only 执行状态流水
REPO-OVERVIEW.md             <- 原始全网搜索总览（906 仓库去重索引的来源文档）
```

## 安装

**DSH / Claude Code / Codex / OpenClaw（SKILL.md 规范）**：把 `ecom-content-arsenal/` 整个目录复制到对应 skills 目录即可：

```powershell
# DSH（本机实测的两处，任选其一或都放）
Copy-Item -Recurse ecom-content-arsenal "D:\DSH NEXT\Harness\dsh-home\skills\ecom-content-arsenal"
Copy-Item -Recurse ecom-content-arsenal "$env:USERPROFILE\.dsh\skills\ecom-content-arsenal"
# Claude Code
Copy-Item -Recurse ecom-content-arsenal "$env:USERPROFILE\.claude\skills\ecom-content-arsenal"
```

DSH 热加载，无需重启；会话技能目录出现 `ecom-content-arsenal` 即生效。

## 用法

装好后直接对 agent 说需求（"做个小红书封面""投千川怎么搭 SOP"），它会按 SKILL.md 里的岗位配方查索引给方案。也可以直接查机读索引：

```powershell
$res = 'ecom-content-arsenal\resources'
# 找小红书相关仓库（按 stars 排序）
Get-Content "$res\repo-index.jsonl" -Encoding UTF8 | ConvertFrom-Json |
  Where-Object { $_.topics -contains 'xiaohongshu' } | Select-Object -First 10 repo,stars,status
# 取某仓库的真实安装命令与限制
Get-Content "$res\cards.jsonl" -Encoding UTF8 | ConvertFrom-Json |
  Where-Object repo -eq 'xpzouying/xiaohongshu-mcp' | Select-Object usage_examples,limitations
```

## 五个岗位配方（摘要）

| 岗位 | 主工具 | 辅助 |
|---|---|---|
| 美工/平面 | `huashu-design` ★31k | `qiaomu-mondo-poster-design` + `hallmark`（去 AI 味） |
| 电商主图/跨境 | `ecommerce-visual-copywriting-skill` | `eCommerce-Skills` + `chinese-sensitive-words-mcp`（合规） |
| 视频剪辑 | `ffmpeg-skill` ★13.5k | `pyJianYingDraft`/`capcut-mate` + `video-shotcraft` |
| 小红书/抖音运营 | `awesome-social-media-skills` | `xiaohongshu-mcp` + `MediaCrawler` + `humanizer` |
| 抖音投手 | `cn-ads-skills` + `bububa/oceanengine` | `claude-ads` + `ad-checkup`（自建 SOP） |

## 已知边界

- 这是**索引 + 方法论**，不含 147 个仓库的源码。要用某个工具按卡片 `source_urls` 去 GitHub 取。
- 失败项（空仓库 / 数字 ID 误入 / SSL 偶发）在卡片 `limitations` 标为 failed，不计为已掌握。
- 三类工具别混：SKILL（改 agent 行为）／MCP（要登录态）／TOOL（独立软件）。平台账号类先小号低频验证。
- AGPL 商用注意：`OpenMontage`、`clipforge`、`Kuhakucai/douyin-mcp` 是 AGPL-3.0。

## 复现

```powershell
python build\fetch_corpus.py 0 4   # 分片抓取（0..3）
python build\retry_failed.py        # 单线程补抓失败项
python build\build_knowledge.py     # 提炼 + 去重
python build\assemble_skill.py      # 组装
python ecom-content-arsenal\scripts\validate_skill.py  # 自检
```

完整 5 段验收与真实输出见 [ACCEPTANCE.md](ACCEPTANCE.md)。

## 许可

索引与卡片内容的版权归各来源仓库所有，本仓库仅做整理与索引；使用前请遵守各仓库自身 LICENSE（AGPL/CC0/MIT 等见卡片 `license` 字段）。

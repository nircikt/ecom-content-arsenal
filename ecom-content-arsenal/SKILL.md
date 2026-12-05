---
name: ecom-content-arsenal
description: 电商/内容岗的全技能武器库——美工、平面设计、视频剪辑、新媒体运营、小红书、抖音、抖音投手共 147 个真实 GitHub 仓库的抓取提炼与去重合并，33 类技能主题、可机读索引与按岗位开箱配方。当用户要做电商主图/详情页、海报封面、短视频批量出片、剪映自动化、小红书图文与发布、抖音采集与上传、千川投放策略，或要查"哪个仓库能干这件事"时使用。
whenToUse: 需要为电商/设计/剪辑/运营/投放任务选择合适工具或技能；需要某个岗位的开箱工作流；需要查证某仓库的真实能力、安装命令、许可证与状态；需要把多平台内容生产串成流水线时。
---

# 电商内容技能武器库（ecom-content-arsenal）

把 147 个真实仓库（来自 `电商技能仓库总览-2026-12-02.md`）的内容抓取、提炼、去重后形成的单一 skill。
不是"文档复述"——每张卡片含 GitHub 实际返回的 README / SKILL.md 真实片段、安装命令、skill 文件路径、许可证与最近推送日期。

## 何时使用

- 用户说"做个小红书封面/电商主图/详情页" → §视觉与电商，选 1 主 1 辅。
- 用户说"批量剪短视频/加字幕/剪映自动化" → §视频。
- 用户说"运营小红书/抖音、采集对标、自动发布" → §平台运营。
- 用户说"投千川/巨量、做投放策略/审计" → §投放。
- 用户问"有没有做 X 的工具/仓库" → 查 `resources/repo-index.jsonl` 与 `skills-index.jsonl`，给仓库名 + stars + 状态 + 安装命令。

## 核心原则

1. **先查索引，不凭记忆**：任何选型先 grep `resources/repo-index.jsonl`（按 category / topic / stars）和 `resources/skills-index.jsonl`（按 canonical_key）；卡片详情在 `resources/cards.jsonl` 按 repo 精确取。
2. **三类工具分清**：
   - `SKILL`＝SKILL.md 指令包，复制进 agent 技能目录即可改行为，零成本；
   - `MCP`＝要登录态/跑服务（小红书/抖音发布类），先小号低频验证；
   - `TOOL`＝独立软件（Python/Docker/桌面端），不会 Python 就让 agent 代跑，或选有 GUI/Docker 的。
3. **一次只选 1 主 + 1 辅**：不要堆同类工具。主工具负责产出，辅工具负责校验/去 AI 味/合规。
4. **发布前过一遍 `compliance`**（中文违禁词检测 MCP）与 `de-ai-writing`（去 AI 味）。
5. **AGPL 商用注意**：`OpenMontage`、`clipforge`、`Kuhakucai/douyin-mcp` 是 AGPL-3.0，闭源/SaaS 分发前看许可；`hikari0511/awesome-amazon-ec-skills` 是 CC0 最宽松。

## 资源文件

| 文件 | 用途 |
|---|---|
| `resources/repo-index.jsonl` | 147 仓库按 stars 排序，含 repo / stars / category / topics / status / license / pushed / desc |
| `resources/skills-index.jsonl` | **33 个去重主题**，每个 canonical_key 唯一，`sources` 列出全部来源仓库 |
| `resources/cards.jsonl` | 147 张知识卡片：真实 capabilities / usage_examples / skill_files / limitations / source_urls |
| `resources/categories.md` | 按岗位分组的可读清单（含每个仓库的 star 与状态） |
| `resources/workflows.md` | 33 个主题 → 仓库速查（已去重） |
| `resources/provenance.json` | 生成时间、来源、覆盖统计 |

检索示例（PowerShell，路径按实际工作区调整）：

```powershell
$res='<skill-dir>\resources'
# 找小红书相关仓库（按 star 排序）
Get-Content "$res\repo-index.jsonl" -Encoding UTF8 | ConvertFrom-Json |
  Where-Object { $_.topics -contains 'xiaohongshu' } | Select-Object -First 10 repo,stars,status
# 取某张卡片的安装命令与限制
Get-Content "$res\cards.jsonl" -Encoding UTF8 | ConvertFrom-Json |
  Where-Object repo -eq 'xpzouying/xiaohongshu-mcp' | Select-Object usage_examples,limitations,skill_files
# 查去重后的技能主题
Get-Content "$res\skills-index.jsonl" -Encoding UTF8 | ConvertFrom-Json |
  Where-Object canonical_key -eq 'short-video' | Select-Object label,sources
```

## 各岗位开箱配方

### 美工 / 平面设计
`alchaincyf/huashu-design`（★31k，一句话出网页/App原型/小红书图文/可编辑PPTX/信息图，92 风格库）
+ `joeseesun/qiaomu-mondo-poster-design`（海报/书封，20 位设计师风格）
+ `houshifang/image` 或 `LillltaChen/ad-Visual-prompter`（127 条 3:4 广告生图 prompt）
+ `Nutlope/hallmark`（去 AI 味设计）。

### 电商（主图 / 详情页 / 跨境）
`feichanggege/ecommerce-visual-copywriting-skill`（主图+PDP/A++文案+本地化 SOP）
+ `nexscope-ai/eCommerce-Skills`（60+ 子技能目录，按需取定价/评论/转化）
+ `hikari0511/awesome-amazon-ec-skills`（Amazon 中文优先，CC0）
+ `TonyWang-hub/mcp-cn-commerce`（8 平台经营数据接口地图；⚠ 自述 `live_verified=false`，真实联调未完成，先当接口地图用）
+ 合规过一遍 `CCCpan/chinese-sensitive-words-mcp`。

### 视频剪辑 / 短视频工厂
`kajisho5/ffmpeg-skill`（42 FFmpeg 工具+MCP，本地）
+ `GuanYixuan/pyJianYingDraft` 或 `Hommy-master/capcut-mate`（生成剪映草稿）
+ `Vincentwei1021/video-shotcraft`（124 镜头配方卡+150 动效预览+剪映工作台）
+ `xixihhhh/clipforge`（商品图→带货短视频，AGPL）/ `zhouxiaoka/autoclip`（长视频→切片）。
不会 Python 就选 `capwise`（macOS 桌面）或 `autoclip`（桌面端）或让 agent 代跑。

### 新媒体 / 小红书 / 抖音运营
`UnderleveledBuilder/awesome-social-media-skills`（先查这个索引）
→ `yanhua1010/self-media-content-workflow` 或 `social-media-skills/skills`（写稿/排期）
→ `xpzouying/xiaohongshu-mcp` / `yzfly/douyin-mcp-server`（发布与采集）
→ `NanmiCoder/MediaCrawler`（对标采集）+ `chubbyguan/chubbyskills`（视频转文字二创）
→ `blader/humanizer`（去 AI 味）+ `CCCpan/chinese-sensitive-words-mcp`（合规）。
抖音数据复盘用 `Kuhakucai/douyin-mcp`（本地跑，读自己创作数据）。

### 抖音投手（自建 SOP——全网没有成品千川技能仓库）
`linxumoney/cn-ads-skills`（巨量/腾讯/小红书投放 SOP）
+ `Hainrixz/claude-ads` 或 `realkimbarrett/advertising-skills`（多平台审计框架）
+ `bububa/oceanengine` 或 `cn755/go_oceanengine`（拉千川真实数据）
+ `bulijiojio99/ad-checkup`（低效花费体检逻辑，浏览器本地算）
+ n8n 模板 `10174`/`14449`（报表告警流水线）。

## 已知事实（别踩坑）

- 147 个仓库里 125+ 个抓到了真实内容；少数抓取失败（仓库改名/空仓库/n8n 数字 ID 误入）在卡片 `limitations` 里标注为 failed，**不计为已掌握**。
- 很多仓库 README 是英文，中文关键词搜不到时改用英文 topic（如 `video-edit`、`ads-buying`）。
- "技能仓库"三类别混用：SKILL（改 agent 行为）、MCP（要登录态）、TOOL（独立软件）。装错类型是最常见的白忙。
- 平台账号类一律先小号低频率跑通再放量；多账号并发 + 频繁发布最易触发风控。
- 本 skill 是**索引与方法论**，不含各仓库源码。要用某个工具时按 `source_urls` 去 GitHub 取，或让 agent 按 `usage_examples` 里的命令安装。

## 更新与自检

- 重新抓取：`python skills-hunt/learned/build/fetch_corpus.py [shard_i] [shard_n]`
- 重建知识：`python skills-hunt/learned/build/build_knowledge.py`
- 重组装：`python skills-hunt/learned/build/assemble_skill.py`
- 自检：`python <skill-dir>/scripts/validate_skill.py`（应输出全部 PASS）

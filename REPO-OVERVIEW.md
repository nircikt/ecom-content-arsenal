# 电商 / 内容岗「技能仓库」全网清单（2026-12-02 快照）

> 覆盖岗位：**美工 · 电商 · 平面设计 · 视频剪辑 · 新媒体运营 · 小红书运营 · 抖音运营 · 抖音投手**
>
> 数据来源与口径
> - GitHub Search API：**58 组关键词**（中英混检），命中 **1,039 条**，去重后 **906 个仓库**（见 [`repos_index.csv`](repos_index.csv)）
> - n8n 模板库 API：16 组关键词实测（见 §10）
> - 对 **33 个候选仓库**逐个拉取根目录结构 + 元数据核验（`inspect.json`），确认「是不是真技能仓库」、有没有 `SKILL.md` / `skills/` / `.claude-plugin/`
> - 星数为 2026-12-02 抓取值；`push` 为最近一次推送日期，可用来判活
>
> 仓库类型（下文表格里的「类型」列）
> - **SKILL**＝`SKILL.md` 型技能包，Claude Code / Codex / Cursor / OpenClaw / WorkBuddy 通用
> - **MCP**＝Model Context Protocol 服务器，让 agent 能读平台数据 / 发布内容
> - **TOOL**＝独立工具（脚本/桌面端/服务），需要单独跑
> - **IDX**＝索引仓库（只给清单和链接，内容在别处）
> - **TPL**＝工作流模板（n8n / Dify / Coze 可导入）

---

## 0. 最短路径（只想立刻开工就看这 8 个）

| 岗位 | 先装这个 | 理由 |
|---|---|---|
| 美工 / 平面 | `alchaincyf/huashu-design` ★31.4k | 一句话出可交付设计：网页/App 原型/小红书图文/可编辑 PPTX/信息图，92 种带样张风格库 + `SKILL.md` |
| 电商（主图/详情页） | `feichanggege/ecommerce-visual-copywriting-skill` ★1.6k | 唯一把「主图 + PDP/A+ + 文案 + 本地化」写成设计 SOP 的 skill |
| 视频剪辑 | `kajisho5/ffmpeg-skill` ★13.5k | 42 个 FFmpeg 工具 + MCP，裁剪/字幕/改竖屏/响度/平台导出全本地 |
| 短视频批量出片 | `xixihhhh/clipforge` ★1.5k | 一张商品图 → 卖点+脚本+画面+配音+字幕，直出抖音小店/小红书/TikTok Shop |
| 新媒体运营 | `UnderleveledBuilder/awesome-social-media-skills` ★356 | 自媒体 skill 索引（含 `catalog.json`），小红书/抖音/公众号/视频号全覆盖，先看它再决定装哪个 |
| 小红书运营 | `xpzouying/xiaohongshu-mcp` ★17.4k | 发布/搜索/互动一条链，MCP 直接挂进 agent |
| 抖音运营 | `yzfly/douyin-mcp-server` ★1.3k + `Kuhakucai/douyin-mcp` ★95 | 前者取无水印视频+文案，后者读**自己账号**的创作数据做复盘 |
| 抖音投手 | `linxumoney/cn-ads-skills` ★27 + `bububa/oceanengine` ★142 | 中文投放技能库（巨量/腾讯/小红书）+ 巨量引擎 Marketing API SDK，自己拼千川 SOP |

---

## 1. 通用底座（技能格式、索引、文案净化）

| 仓库 | ★ | 类型 | push | 是什么 / 怎么用 |
|---|---|---|---|---|
| `anthropics/skills` | 203.4k | SKILL | 12-01 | 官方 Agent Skills 仓库，`SKILL.md` 规范的源头，写自己的 skill 前先读它 |
| `obra/superpowers` | 330.8k | SKILL | 11-28 | agentic skills 框架 + 工作方法论，适合把一堆 skill 组织成流程 |
| `ComposioHQ/awesome-claude-skills` | 80.8k | IDX | 09-18 | 最大 skill 索引，按场景分类，找长尾需求快 |
| `coreyhaines31/marketingskills` | 63.9k | SKILL | 12-01 | 营销技能集（转化优化/文案/SEO/分析/增长），带 `evals/` 与校验脚本，工程化程度最高 |
| `blader/humanizer` | 76.0k | SKILL | 11-19 | 去 AI 味：把生成文案改成真人笔感。**小红书/抖音文案的刚需前置** |
| `alirezarezvani/claude-skills` | 30.8k | SKILL | 12-02 | 410 skills / 120 agents，含 marketing、product、business ops 大类 |
| `jnMetaCode/agency-agents-zh` | 22.5k | SKILL | 12-01 | 277 个中文专家角色，**含 64 个中国市场原创角色（小红书/抖音/微信/飞书）**，配 `agency-orchestrator` 做 DAG 协作 |
| `anthropics/claude-plugins-official` | 48.9k | SKILL | — | 官方插件市场索引 |
| `sickn33/agentic-awesome-skills` | 50.7k | IDX | — | 另一份大规模 skill 索引 |
| `social-media-skills/skills` | 474 | SKILL | 10-15 | 106 个社媒 skill：策略/写作/视频/设计/平台增长/发布/分析，通用性强 |
| `UnderleveledBuilder/awesome-social-media-skills` | 356 | IDX+SKILL | 11-30 | **自媒体运营专用索引**，`catalog.json` 机读，千问/豆包/OpenClaw/CC/Codex 都能用 |

---

## 2. 美工 / 平面设计

| 仓库 | ★ | 类型 | push | 能力点 |
|---|---|---|---|---|
| `nextlevelbuilder/ui-ux-pro-max-skill` | 157.1k | SKILL | 12-01 | 跨平台 UI/UX 设计智能（偏界面，做落地页/店铺装修可借） |
| `Nutlope/hallmark` | 64.5k | SKILL | 11-11 | 反「AI 味设计」（anti-slop），出图/排版去塑料感 |
| `alchaincyf/huashu-design` | 31.4k | SKILL | 11-23 | HTML-native 设计：网页 / App 原型 / App Store 宣传图 / **小红书图文** / 可编辑 PPTX / 动画 / 信息图；6 候选挑 3 方向，92 风格库带样张 |
| `houshifang/image` | 217 | IDX | 11-12 | 给设计师的 AI 图片提示词灵感库：APP / 运营 / 海报 / 插画 / 品牌 / 电商，每张图配可复制 prompt |
| `joeseesun/qiaomu-mondo-poster-design` | 1.4k | SKILL | 03-19 | 一句话出大师级海报/书封/专辑封；基于 20 位传奇海报设计师自动选风格，默认 9:16 |
| `joeseesun/qiaomu-ui-learn-agy` | 171 | SKILL | — | 13,500+ 真实设计图库 / 62 交互组件词典 / 44 视觉风格，做风格复刻 |
| `joeseesun/qiaomu-cover-design` | 45 | SKILL | — | Obsidian 内把笔记做成**可编辑封面与海报**（AI 排版+生图改图+导出） |
| `jiji262/claude-design-skill` | 228 | SKILL | 11-23 | 便携设计 skill：HTML 交付物——deck / 落地页 / 海报 |
| `referodesign/refero_skill` | 379 | SKILL+MCP | 11-25 | research-first 设计：150K+ 真实 App 屏幕与流程（Refero MCP）做参考 |
| `sidiangongyuan/paper-figure-to-figma` | 194 | SKILL | 11-05 | 把图重建为 **可编辑 Figma 矢量**（原生文字/曲线/渐变） |
| `mattypark/Motion-graphics-skill` | 187 | SKILL | 10-08 | 动效 + 视频剪辑 skill：规划、动画、剪辑、字幕 |
| `LEON-gittech/Skill2Poster` | 107 | SKILL | 06-18 | 论文 → A0 HTML/PDF 海报（排版逻辑可迁移到电商长图） |
| `southleft/figma-console-mcp-skills` | 102 | SKILL+MCP | 08-16 | Figma Console MCP 能力包成 Markdown skill（设计系统/无障碍） |
| `pen9un/art-prompt-system` | 79 | TOOL | 09-10 | 中文 AI 绘画提示词生成器/优化器/模板库，设计师出图助手 |
| `LillltaChen/ad-visual-prompter` | 0 | IDX | 10-04 | **127 条实测 3:4 竖版广告生图提示词**，覆盖产品/品牌/营销/电商，编号可检索 |
| `crawfordxx/xiaoma-durex-copywriter` | 348 | SKILL | 08-08 | 杜蕾斯式文案 + 海报：8 个文案公式 + 从 260 张海报拆的视觉系统 + 出图/代码排版管线 |

---

## 3. 电商（含跨境 / 亚马逊 / 国内平台）

| 仓库 | ★ | 类型 | push | 能力点 |
|---|---|---|---|---|
| `feichanggege/ecommerce-visual-copywriting-skill` | 1.6k | SKILL | 10-30 | 电商视觉文案 SOP：主图、PDP/A+、卖点文案、本地化；带 `agents/`、`docs/`、`SKILL.en.md` |
| `nexscope-ai/eCommerce-Skills` | 1.6k | SKILL | 11-11 | **目录式 60+ 子技能**：选品研究、竞品定价、转化率优化、评论分析、品牌保护、跨境……每个一个目录 |
| `liangdabiao/amazon-sorftime-research-MCP-skill` | 1.3k | SKILL+MCP | 11-30 | 亚马逊选品：Listing 全维度穿透 + 全品类/关键词/差评/市场调研（接 Sorftime/西柚 MCP） |
| `nexscope-ai/Amazon-Skills` | 925 | SKILL | 11-11 | 亚马逊卖家向：关键词研究、竞品分析、Listing 体检 |
| `xjli360/sealeap-amazon-skills` | 465 | SKILL | 10-16 | 亚马逊选品/Listing/广告/库存/运营的可复用 skill |
| `hikari0511/awesome-amazon-ec-skills` | 276 | IDX | 11-19 | 跨境 skill 合集（中文优先，Amazon 出海 + 1688 上游），带 `SKILLS_TEMPLATE.md` 可自己投稿 |
| `backtrue/thinkwithblack-skill` | 283 | SKILL | 12-01 | **365 个营销 skill（繁中/英）**：文案、广告预算、毛利、CRM、邮件 |
| `Lifecycle-Innovations-Limited/claude-ops` | 565 | SKILL | 12-02 | 商业操作系统：57 skills / 21 agents + 守护进程，统一收件箱 |
| `TonyWang-hub/mcp-cn-commerce` | 106 | MCP | 11-30 | 中国电商**经营数据**连接器：抖店/京东/淘宝/拼多多/巨量引擎等 8 平台、155 工具。⚠ README 自述 `live_verified=false`，真实商家联调未完成，先当接口地图用 |
| `wendysun718/my-codex-skills` | 38 | SKILL | 09-18 | 妙手 ERP / TikTok Shop 运营 + 国内商品图、朋友圈文案、带货短视频脚本提示词 |
| `zhouzilai626/ecommerce-detail-page-generator` | 34 | SKILL | 05-05 | 转化导向详情页工作流：抖音/淘宝/天猫/小红书/拼多多/Amazon 详情图、文案、买家视角审核、批量 |
| `xianglouw/ecom-agent-skills` | 13 | SKILL | 09-15 | 跨境一条龙：查规则费率、清后台乱表、单据拍照记账、选品利润定价、广告脚本、直连 12 家视频模型、投放复盘，**每步交付 Excel** |
| `dzLin1820372845/review-ai-generator` | 4 | TOOL | 08-06 | 批量拟人评价生成系统（看图识品 + Skill 提示词体系 + 风格反推） |
| `fancy5166/runninghub-image-connector` | 0 | TOOL | 09-29 | 主图/详情页/模特换背景/老图 4K：90+ 图像模型（Seedream/千问/悠船/Topaz），中文 prompt 直用 |
| `meiqiu912/awesome-ai-prompts-for-ecommerce` | 0 | IDX | 11-27 | 电商运营提示词清单：选品、详情页文案、商品出图、客服话术 |
| `JayWang777/GrowthPilot` | 1 | TOOL | 07-27 | 电商增长 agent：商品洞察、用户分析、营销策略、小红书种草、抖音脚本、详情页优化 |
| `mofung1/i-studio` | 1 | TOOL | 12-02 | 电商视觉平台（文生图/参考图/商品图/反推 prompt + 运营后台，Docker 部署） |

---

## 4. 视频剪辑 / 短视频流水线

| 仓库 | ★ | 类型 | push | 能力点 |
|---|---|---|---|---|
| `OpenMontageInc/OpenMontage` | 85.0k | SKILL+TOOL | 12-01 | Agentic 视频生产系统：12 条管线 / 100+ 工具 / 700+ skill 与知识文件（AGPL-3.0，商用注意） |
| `Vincentwei1021/video-shotcraft` | 24.1k | SKILL | 11-29 | Remotion 电影感产品片：124 张镜头配方卡 + 150 动效预览 + 卡点 + 声音设计 + **剪映**工作台 |
| `zhouxiaoka/autoclip` | 20.4k | TOOL+MCP | 12-02 | 开源 OpusClip：长视频→短视频，自动字幕/封面/发布文案，适配抖音/小红书/TikTok/Reels |
| `kajisho5/ffmpeg-skill` | 13.5k | SKILL+MCP | 12-01 | 42 个 FFmpeg 工具 + 机器可读契约 + MCP：切、字幕、改竖屏、响度、平台导出，全本地 |
| `GuanYixuan/pyJianYingDraft` | 5.1k | TOOL | 10-14 | Python 生成**剪映草稿**并导出，构建全自动剪辑/混剪流水线（CapCut 版见 pyCapCut） |
| `0xsline/OpenChatCut` | 3.4k | TOOL | 12-01 | 本地优先的对话式剪辑器，专业多轨时间线 + Agent Skills |
| `nateherkai/herk-edit-kit` | 3.3k | SKILL | 10-14 | 15 个剪辑 skill：Reels / Shorts / 长视频，用 Codex 或 CC 剪 |
| `Hao0321/video-autopilot-kit` | 2.4k | TOOL | 11-13 | 自填数据的短视频自动化框架：**CapCut JSON + ffmpeg** + 编排 |
| `andyhuo520/digital-human-koubo` | 2.3k | SKILL+TOOL | 10-31 | 一张照片出数字人口播（Renoise MCP）+ 5 种剪辑风格 + 48 创作者配方 |
| `Hommy-master/capcut-mate` | 2.2k | TOOL | 11-29 | 开源剪映小助手：生成/下载草稿文件，**扣子插件**，Docker + 桌面端 |
| `xixihhhh/clipforge` | 1.5k | TOOL+SKILL | 11-30 | 商品图 → 卖点/脚本/画面/配音/字幕，锁定原图不变形，批量出带货短视频（AGPL） |
| `joeseesun/opus-video-prompts` | 1.3k | IDX | — | 用代码生成视频的 54 个案例 + 可直接复制提示词 |
| `joeseesun/capwise` | 211 | TOOL | — | macOS 录屏 + AI 剪辑工作台（双语字幕/配音/封面/提词器） |
| `mattypark/Motion-graphics-skill` | 187 | SKILL | 10-08 | 动效设计 + 剪辑（与 §2 同源，剪辑侧同样可用） |
| `iart-ai/ad-video-skills` | 26 | SKILL | 11-11 | 广告视频批量：一个动效模板 → 一批同品牌素材，A/B 变体 |

---

## 5. 新媒体运营 / 内容矩阵

| 仓库 | ★ | 类型 | push | 能力点 |
|---|---|---|---|---|
| `Panniantong/Agent-Reach` | 116.5k | MCP | 11-24 | 让 agent 读全网：X/Reddit/YouTube/GitHub/B站/小红书等，选题调研底座 |
| `krillinai/OpenCreator` | 14.6k | TOOL | 11-30 | 创作者工作台：翻译配音 120+ 语言 + 剪辑/分发 |
| `ScrapeCreators/social-media-research-skills` | 8.5k | SKILL | 08-26 | 社媒研究：异常爆款、评论挖掘、竞品拆解、**广告库** |
| `zubair-trabzada/ai-marketing-claude` | 3.0k | SKILL | 03-02 | 15 个营销 skill + 并行子 agent：审站、生成策略 |
| `chubbyguan/chubbyskills` | 1.4k | SKILL | 10-14 | 14 个采集 skill：抖音/B站/小红书/公众号/X/播客 → 图文存图、视频转文字稿（字幕优先、免 GPU）、RSS 简报 + 知识库 MCP |
| `kostja94/marketing-skills` | 1.2k | SKILL | 11-06 | 160+ skills：SEO、社媒、达人、40+ 页面类型、付费广告、渠道策略 |
| `sergebulaev/instagram-skills` | 985 | SKILL | 12-02 | IG 营销：文案、轮播、钩子、标签策略、一周排期 |
| `Affitor/affiliate-skills` | 824 | SKILL | 10-19 | 50 个联盟营销 skill：找趋势内容、数据支撑的帖子、信息图 |
| `yanhua1010/self-media-content-workflow` | 755 | SKILL | 11-09 | **中文自媒体闭环**：brief、趋势研究、平台原生文案（小红书/公众号/X/YouTube）、短视频、发布、分析 |
| `OpenClaudia/openclaudia-skills` | 754 | SKILL | 12-01 | 78 个营销 skill：SEO/GEO/内容/邮件/广告/分析/增长，带 CLI |
| `minhnv0807/ai-business-skills` | 725 | SKILL | 11-05 | 138 个双语营销 skill（4 个角色 SOP） |
| `blacktwist/social-media-skills` | 694 | SKILL | 11-05 | 文字优先平台的社媒策略/创作/分析 |
| `jihe520/social-push` | 552 | SKILL | 06-28 | 中文社媒自动化 skill，自进化工作流 |
| `social-media-skills/skills` | 474 | SKILL | 10-15 | 106 skill（与 §1 同源，运营侧最全单一仓库） |
| `backtrue/thinkwithblack-skill` | 283 | SKILL | 12-01 | 365 营销 skill（繁中），文案/预算/毛利/CRM |
| `CCCpan/chinese-sensitive-words-mcp` | 104 | MCP | 03-15 | **中文违禁词检测**（小红书/抖音/快手/B站），风险分级 + 安全替换建议——发布前必过 |
| `zhouq2039-lang/self-media-content-ops` | 5 | SKILL | 05-20 | 自媒体内容运营闭环：选题→创作→发布→迭代 |
| `yeekii6699-prog/ai-content-ops` | 4 | SKILL | 06-09 | 内容生产框架 + **32 个 skill**（选题校准/创作/视频/发布/复盘） |
| `guanyun-official/guanyun-workspace` | 0 | SKILL | 08-24 | 内容运营 workspace：飞书当脸、CLI agent 当手、Bitable 当账本 |
| `RickZhang777/rick-business-skills` | 0 | SKILL | 07-03 | 首个技能可从灰豚导出小红书对标账号当日新增笔记 |
| `yancyfeng999-star/luer-content-engine` | 0 | SKILL | 07-22 | 小红书采集 + 分析 + 文案 + 行业报告完整工作流 |
| `yang1049124581-oss/Multi-platform-pipeline` | 1 | TOOL | 09-14 | 多平台内容管线：选题/写作/审核/排版/发布/链接汇总 |

---

## 6. 小红书专项（发布 / 采集 / 图文生成）

**A. MCP / 发布（让 agent 直接操作账号）**

| 仓库 | ★ | push | 说明 |
|---|---|---|---|
| `xpzouying/xiaohongshu-mcp` | 17.4k | 11-30 | 最主流的 XHS MCP（Go，Apache-2.0，有 Dockerfile/AGENTS.md），登录、搜索、发布、互动 |
| `dreammis/social-auto-upload` | 17.2k | 11-27 | 一次上传到抖音/小红书/视频号/TikTok/YouTube/B站，含 `export_douyin_cookie.sh`、Docker |
| `iFurySt/RedNote-MCP` | 1.1k | 2025-05 | 早期 RedNote MCP，读笔记/搜索 |
| `autoclaw-cc/xiaohongshu-mcp-skills` | 282 | 03-05 | 把上面的 MCP 包成 skill 用法 |
| `aicu-icu/xhs-mcp-server` | 182 | 03-13 | 秒级工具调用：笔记/用户搜索、通知监控 |
| `YYH211/xiaohongshu` | 180 | 2025-11 | Web App：主题 → 内容 → 自动发布（MCP 串工具） |
| `luyike221/xiaohongshu-mcp-python` | 148 | 05-13 | Python 版，侧重自动发布 |
| `hekaixin66-sketch/xiaohongshuritter` | 141 | 04-05 | **多账号多并发** MCP（矩阵运营） |
| `ToDieOrNot/xiaohongshu-mcp-nodejs` | 81 | 01-04 | Node 重构：多账号矩阵、反风控、采集与发布 |
| `Algovate/xhs-mcp` | 59 | 05-17 | MCP + CLI：登录/发布/搜索/推荐 |
| `Youhai020616/xiaohongshu` | 33 | 09-12 | CLI 工具，MCP + CDP 双引擎 |

**B. 采集 / 下载（选题与对标分析）**

| 仓库 | ★ | push | 说明 |
|---|---|---|---|
| `NanmiCoder/MediaCrawler` | 72.1k | 11-26 | 小红书/抖音/快手/B站/微博/贴吧/知乎 笔记与评论爬虫（最常用的一套） |
| `JoeanAmier/XHS-Downloader` | 13.5k | 11-25 | 小红书链接提取/作品采集，FastAPI + Docker |
| `icekale/rednote-downloader` | 77 | 09-24 | 自托管 RedNote/X/Douyin 下载（Docker/Unraid） |
| `feitangyuan/kankan-shoucang` | 64 | 08-20 | 收藏夹救星：拖拽导入 + OCR + 自动分类，**不用登录态**，本地 |
| `aasejacobsen56168/fastdown` | 52 | 11-12 | 公开分享链接 → 无水印直链（CLI/MCP/REST） |
| `fancyyan/xiaohongshu-content-collector` | 35 | 10-01 | Chrome 扩展：被动采集 + 多模态分析（爆款拆解/仿写/标签/视觉诊断）+ 导出训练集 |

**C. 图文 / 文案生成（小红书风格）**

| 仓库 | ★ | push | 说明 |
|---|---|---|---|
| `ziguishian/xhs-visual-director-skill` | 1.6k | 07-03 | **视觉导演**型 skill：判任务 → 选风格 → 图文结构 + 逐页视觉方案 + 生图 prompt + 发布文案 + 自检清单 |
| `mythkiven/rednote-director-skill` | 38 | 06-14 | 同类：轮播规划、封面内页、生图 prompt、文案（Cursor/Claude/Codex） |
| `wuyoscar/Vibepost` | 95 | 12-02 | Markdown → 小红书图文卡片/长图/实况照片的桌面 App，本机排版 |
| `kunhai1994/xhs-research` | 50 | 03-29 | 开箱即用的小红书调研 skill（基于 last30days + xhs-mcp） |
| `Rik1106/xiaohongshu-content-workflow` | 1 | 10-13 | 项目式 skill：研究、写作、视频规划、证据回溯 |
| `hcsc520-ship-it/medcard-ip` | 3 | 09-10 | 医学健康垂类图文工作流：选题/循证核验/分镜/中文生图 prompt + 四份 Word |
| `lmzdjj1/XHS-Agent` | 2 | 05-12 | 主题 → 标题/标签/正文/封面 prompt |
| `wbin888/vincent_xhs_skill` | 0 | 11-14 | 爆款封面 & 招生海报：21 种视觉风格自动推荐 + 完整生图 prompt |
| `ifeihong/saic-audi-xhs` | 1 | 07-21 | 品牌号样例：7 层维度 → 3:4 高端封面 prompt + 完整文案 |
| `jasonmarkppp/crayon-shinchan-xhs-skill` | 0 | 10-16 | 把资料改写成蜡笔小新主题多页图文 |
| `sunnybelt/XHS_Operation` | 0 | 05-16 | 搜知识 → 出图 → 文案 → 发布 全链 |
| `prism-invest-hqhub/chinese-prompt-templates` | 0 | 06-25 | 500+ 中文 prompt 模板（小红书/抖音/公众号爆款） |

---

## 7. 抖音专项（采集 / 下载 / 上传 / 账号数据）

| 仓库 | ★ | 类型 | push | 能力点 |
|---|---|---|---|---|
| `yikart/AiToEarn` | 29.0k | TOOL | 12-02 | 全平台内容分发（含抖音），Docker Compose 起整套 |
| `putyy/res-downloader` | 21.7k | TOOL | 11-23 | 视频号/小程序/抖音/快手/小红书/直播流/m3u8 资源下载 |
| `Evil0ctal/Douyin_TikTok_Download_API` | 21.7k | TOOL+MCP | 12-01 | 自托管抖音/TikTok/B站采集 + 无水印下载 + 离线转写，**支持 MCP**，Docker |
| `JoeanAmier/TikTokDownloader` | 17.8k | TOOL | 12-02 | 抖音/TikTok 作品下载与数据采集（CSV 导出） |
| `dreammis/social-auto-upload` | 17.2k | TOOL | 11-27 | 抖音/小红书/视频号/TikTok/YouTube/B站 自动上传 |
| `ihmily/DouyinLiveRecorder` | 11.3k | TOOL | 04-01 | 直播录制（多平台，循环值守，多人录制） |
| `yzfly/douyin-mcp-server` | 1.3k | MCP+SKILL | 07-02 | 无水印链接 + 视频文案提取，附 `douyin-video.skill` |
| `Kuhakucai/douyin-mcp` | 95 | MCP | 07-29 | **本地跑**的创作者数据 MCP：查询/对比/复盘自己作品表现，有 `easy-install.ps1` 与合规声明 |
| `WJZ-P/douyin-upload-mcp-skill` | 92 | MCP+SKILL | 04-01 | 浏览器自动化的视频/图文上传 |
| `lancelin111/douyin-mcp-server` | 35 | MCP | 06-12 | 自动上传服务 |
| `skepty2333/Douyin-full-stack-summarizer` | 42 | MCP | 10-31 | 抖音视频 → 结构化笔记 → 可被 MCP 查询的 SQL 知识库 |
| `yfishyon/doumcp` | 32 | MCP | 10-11 | LSPosed 模块，让 AI 通过 MCP 操控 App 端抖音 |
| `pazwusimple-netizen/douyin-mcp` | 25 | MCP | 03-14 | 读抖音（搜索/内容理解） |
| `Lozzi1910/Douyin-mcp` | 24 | MCP | 06-04 | 搜用户、读/发私信 |
| `lawcontinue/douyin_mcp` | 21 | MCP | 2025-10 | 普法垂类样例：内容传播 + IP + 导流 |
| `Zskkk/tiktok-ssl-bypass-skill` | 21 | SKILL | 07-09 | Cronet 系 App（TikTok/抖音）SSL pinning 绕过，抓包/逆向用 |
| `TangZijian-Hanakhhu/Hotspot` | 1 | TOOL | 07-13 | 12 源热搜+热门视频 → 三级分类 → LLM 热点日报（GitHub Actions 定时） |
| `8862380/i-` | 3 | TOOL | 12-01 | 24h 内容数据监控台：B站真实数据 + 抖音/快手热榜 + 对标/赛道/人群分析 |
| `williamwg2025/openclaw-multi-cli` | 3 | TOOL | 03-27 | 多平台采集（小红书/B站/知乎/抖音），内置反爬/缓存/清洗 |

---

## 8. 抖音投手 / 信息流投放（最薄的一块，附自建方案）

**A. 通用投放技能库**

| 仓库 | ★ | push | 说明 |
|---|---|---|---|
| `realkimbarrett/advertising-skills` | 793 | 03-26 | 直复式广告 + 付费投放 + 漏斗 + 文案系统（`skills/` + `VERSIONS.md`） |
| `zubair-trabzada/ai-ads-claude` | 301 | 04-08 | 广告策略引擎：完整策略 + 各平台规格素材 |
| `Hainrixz/claude-ads` | 119 | 10-27 | 多平台投放**审计与优化**：Google/Meta/TikTok/LinkedIn/MS/Apple/YouTube，`/ads update` 自动更新平台规则 |
| `adkit/ads-skills` | 47 | 11-28 | 投放执行向：策略、账户结构、定向、素材、预算 |
| `itallstartedwithaidea/agent-skills` | 46 | 04-12 | Google Ads 管理 73+ skill / 10 类 |
| `arturseo-geo/marketing-skill` | 40 | 03-24 | 战役/漏斗/广告文案（Google/Meta/LinkedIn）+ 人群与定位 |
| `avectats7/copy-that-sells` | 27 | 10-31 | 会卖的文案：平面/OOH/户外/标题/落地页 |
| `LuCheremisina/marketing-skills` | 15 | 11-16 | 27 个工作流，含 Yandex 广告分析 |

**B. 中文投放（巨量 / 千川 / 小红书）**

| 仓库 | ★ | push | 说明 |
|---|---|---|---|
| `linxumoney/cn-ads-skills` | 27 | 10-07 | **中国市场广告投放技能库**：巨量 / 腾讯广告 / 小红书 / 私域漏斗，本土化改编自 advertising-skills（有商用授权说明） |
| `bulijiojio99/ad-checkup` | 1 | 11-15 | 投流体检：上传亚马逊/抖音千川/小红书广告报表，找有统计依据的低效花费（**浏览器本地计算**，不上传） |
| `SeaWork-Labs/lingyi-channels-ad-roi` | 0 | 12-02 | 视频号/抖音/小红书/快手/B站 多平台投放计划 + ROI/保本线测算 + 投后归因（ROI 四要素） |

**C. 巨量引擎 / 千川 工程侧（自己搭投放系统时用）**

| 仓库 | ★ | push | 说明 |
|---|---|---|---|
| `bububa/oceanengine` | 142 | 11-16 | 巨量引擎 Marketing API **Go SDK**（最成熟） |
| `cn755/go_oceanengine` | 36 | 2025-10 | 千川 + 巨量广告管理平台（Go + React + TS）全栈样板 |
| `wu-shaobing/go_oceanengine_vue` | 21 | 2025-12 | 企业级广告管理系统：广告主/投放/创意/数据监控 |
| `whalesky-labs/oceanengine-sdk-php` | 14 | 11-24 | PHP SDK |
| `ZeroSeeker/oceanengine` | 6 | 2024-02 | 接口封装 + 广告回传 |
| `andyleimc-source/oceanengine-mcp` | 4 | 04-13 | 把巨量引擎包成 MCP（实验性） |

> **实测结论**：直接搜「抖音投流 / 千川 / 巨量引擎」在 GitHub 上只命中 **3 / 0 条**有效仓库，多数是涨粉广告。
> 中国「千川投手」目前**没有成品技能仓库**，可行路径是三条自建：
> 1. `cn-ads-skills` 的账户结构/出价/素材 SOP → 改成千川版本（替换平台字段）；
> 2. `bububa/oceanengine` 或 `cn755/go_oceanengine` 拉真实报表 → 喂给 `ad-checkup` 那类「低效花费体检」逻辑；
> 3. n8n 的 Google Ads / Meta Ads 模板（§10）把「拉报表 → 分析 → 告警」流程照搬，只换数据源。

---

## 9. 阿里 / 京东 / 拼多多 / 私域相关散件

| 仓库 | ★ | 说明 |
|---|---|---|
| `goesByhc/cn-scraper-mcp` | 86 | 让 agent 搜中文互联网：淘宝、京东、小红书、知乎、微博、B站（MCP） |
| `Jack-Cherish/python-spider` | 19.9k | 爬虫实战合集（淘宝/京东/B站/抖音等），学习向 |
| `mashukui/mashukui.github.io` | 0 | 采集工具产品页汇总：抖音/快手/小红书/微博/蒲公英/YouTube |
| `EveryInfra`（`everyinfra-agent-plugins`） | 1.1k | 采集 API 插件：TikTok/IG/Amazon/YouTube/XHS |
| `Daily-AC/omnireach` | 24 | 读「登录墙内」的中文互联网（公众号/小红书/抖音/B站） |

---

## 10. 非 GitHub 的「现成仓库」：n8n 模板库实测

`api.n8n.io/templates/search` 逐词实测（可直接打开 `https://n8n.io/workflows/<id>` 导入）：

| 关键词 | 命中 | 代表模板（id / 名称） |
|---|---|---|
| `xiaohongshu` | 7 | 15817 关键词建议 · 15809 笔记评论采集 · 15792 用户已发布笔记 · 15739 按关键词搜用户 |
| `douyin` | 4 | 15885 视频评论+回复 · 15882 用户作品列表 · 15880 搜用户 · 15878 搜视频 |
| `tiktok` | 130 | 10000 AI 数字人成片（VEED+ElevenLabs）· 5835 Veo3 Fast 低成本成片并发布 · 5434 达人主页采集 |
| `ecommerce` | 60 | 4987 2D 图→3D 产品视频 · 10514 UGC 促销视频 · 10063 商品目录批量视频 |
| `shopify` | 227 | 17033/16896 商品图生成（棚拍/模特）· 18861 图→Listing（Claude）· 12286 新品→SEO 博客 |
| `ads` | 143 | 10174 PPC 战役智能优化 · 14449 Google Ads 搜索词浪费告警 |
| `facebook ads` | 42 | 3406 表格→FB 广告 · 6328 FB 报表自动化 · 10427 投放分析并回写 Sheets |
| `subtitle` | 14 | 9589 Whisper 生成 SRT/LRC · 20987 烧字幕 · 17184 Edge TTS 配音+卡拉OK字幕 |
| `seo blog` | 48 | 6067 SEO 长文（Perplexity+GPT+WordPress） |
| `social media post` | 41 | 8559 一次生成并发布 5 平台图文轮播 · 18026 排期发帖包 |
| `content calendar` | 9 | 13103 周内容日历 · 16979 表格日历排期发布 |
| `product listing` | 5 | 10008 图→Shopify Listing（Gemini+Airtable） |
| `poster` | 3 | 9694 Lightroom→IG 自动发帖（AI 文案） |
| `video editing` | 1 | 11584 YouTube 长视频抽爆款片段（Gemini+FFmpeg） |

> n8n 这条线的价值：**采集/发布/报表**这些"脏活"它比 skill 成熟；而"判断/写文案/出视觉方案"交给 §2–§8 的 skill。
> 国内平台（小红书/抖音）的 n8n 模板基本都依赖第三方 API（JustOneAPI 等），需要自备 token。

其他有货的市场（非 GitHub，按需取）：
- **Dify 插件市场** `marketplace.dify.ai`：模型/工具插件 + 工作流模板
- **Coze / 扣子商店**：`capcut-mate` 这类剪映插件就在扣子上架；国内平台插件最全
- **Claude Skills 市场**：`skillsmp.com`、`claude-plugins.dev`（按 skill 名检索，能直接看到 SKILL.md 全文）

---

## 11. 五个岗位的开箱配方

**① 美工 / 平面设计**
`huashu-design`（出成品）+ `qiaomu-mondo-poster-design`（海报风格）+ `houshifang/image` 或 `ad-visual-prompter`（prompt 库）+ `hallmark`（去 AI 味）→ 产出：主图/海报/小红书封面/PPTX。

**② 电商运营（含跨境）**
`ecommerce-visual-copywriting-skill`（视觉+文案 SOP）+ `nexscope-ai/eCommerce-Skills`（按需取子技能：定价/评论/转化）+ `mcp-cn-commerce`（经营数据接口地图，先别指望 live）+ `chinese-sensitive-words-mcp`（合规过一遍）→ 产出：主图/详情页/Listing/竞品表。

**③ 视频剪辑 / 短视频工厂**
`ffmpeg-skill`（硬处理）+ `pyJianYingDraft` 或 `capcut-mate`（草稿进剪映）+ `video-shotcraft`（镜头配方）+ `clipforge`/`autoclip`（批量出片）→ 产出：竖版成片 + 字幕 + 封面 + 发布文案。

**④ 新媒体 / 小红书 / 抖音运营**
`awesome-social-media-skills`（选品式索引）→ 装 `self-media-content-workflow` 或 `social-media-skills`（写稿/排期）+ `xiaohongshu-mcp` / `douyin-mcp-server`（发布）+ `MediaCrawler`（对标采集）+ `chubbyskills`（视频转文字做二创）+ `humanizer`（去 AI 味）→ 产出：选题库 + 图文/短视频 + 数据复盘。

**⑤ 抖音投手（自建 SOP）**
`cn-ads-skills`（账户结构/出价/素材模板）+ `claude-ads` 或 `advertising-skills`（审计框架）+ `oceanengine` SDK / `go_oceanengine`（拉千川数据）+ `ad-checkup`（低效花费体检逻辑）+ n8n `10174/14449`（报表告警流水线）→ 产出：素材脚本库 + 日报/周报 + 减亏清单。

---

## 12. 选型与避坑（这次扫出来的真实情况）

1. **star 与可用性严重脱钩**：`huashu-design`（31k）这类是真能交付的；也有 0★ 但结构完整的（`wbin888/vincent_xhs_skill`、`SeaWork-Labs/lingyi-channels-ad-roi`）。判断标准按顺序：有 `SKILL.md`/`skills/` → 有 `examples/` → `pushed_at` 在近 3 个月 → README 写清输入输出。
2. **"技能仓库"三类要分清**：SKILL（改 agent 行为，零成本）／MCP（要登录态、要跑服务）／TOOL（要 Python/Docker）。把 TOOL 当 SKILL 装是最常见的白忙。
3. **平台账号类必须先小号验证**：`xiaohongshu-mcp`、`social-auto-upload`、`xiaohongshuritter`（多账号并发）、`douyin-upload-mcp-skill` 全部依赖浏览器登录态；多账号并发 + 频繁发布是最容易触发风控的组合，务必先单号低频率跑通。
4. **AGPL 注意商用**：`OpenMontage`、`clipforge`、`Kuhakucai/douyin-mcp` 是 AGPL-3.0，SaaS 化/闭源分发前先看许可；`hikari0511/awesome-amazon-ec-skills` 是 CC0，最宽松。
5. **广告/投放类多在"框架"层**：真正写平台字段的是 `cn-ads-skills`、`claude-ads`；千川细节还得自己补，别指望开箱即用。
6. **数据可信度要看自述**：`mcp-cn-commerce` 明确写 `live_verified=false`（8 平台 155 工具但真实商家未联调），这种诚实标注的仓库反而更值得读。
7. **n8n/Coze 是补位不是替代**：国内平台模板大量依赖付费第三方 API（JustOneAPI 等），预算要算进去。

---

## 13. 附件（同目录）

| 文件 | 内容 |
|---|---|
| [`repos_index.csv`](repos_index.csv) | **906 个仓库**去重索引：repo / url / stars / last_push / language / categories / 命中关键词 / 描述（可按岗位列筛） |
| `gh_raw.json` | 58 组查询的原始结果（含每组 total_count，可复算） |
| `n8n_raw.json` | 16 组 n8n 关键词命中的模板 id 与名称 |
| `inspect.json` | 33 个重点仓库的根目录结构 + 许可 + 星数核验 |
| `gh_search.py` / `inspect.py` / `to_csv.py` | 复跑脚本（改关键词即可再扫一轮） |

> 复跑方式（如需下周更新一轮）：
> `python skills-hunt\gh_search.py` → 新增查询会自动追加；`python skills-hunt\to_csv.py` 重新生成索引。

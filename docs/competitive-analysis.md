# L1mind 曝光调研：关键词与渠道

> 调研日期：2026-12-28 ｜ 方法：GitHub Search API（按 stars 排序，多组中英文关键词）+ 技能目录站（skills.dawsondx.top、ai-powered.com）+ 思维工具站点（untools.co、zenofthinking.com）交叉核对。星数为调研时点快照，会变动。
>
> **这份文档只做一件事：回答「搜什么词、在哪些地方，能让找思维模型 / 决策流程 / AI 思考 Skill 的人撞到 L1mind」。** 不做产品对标，不做优劣评价；出现的其他项目与站点只作为「这些词下目前能搜到什么」与「可以投链接的曝光位」，不构成比较。

## 1. 搜索意图 → 关键词 → 仓库内落点

| 用户在搜什么 | 主关键词 | 长尾词 | 仓库内落点 |
|---|---|---|---|
| 思维模型清单 | 思维模型、mental models、thinking models | 查理芒格 100 个思维模型、多元思维模型、Munger 100 mental models、认知偏差 checklist、latticework of mental models | 标题、首段、矩阵节、关键词节、README.en |
| 决策 / 分析流程 | 决策框架、决策流程、decision-making framework、problem-solving framework | 决策日志、二阶思考、归零风险、红队、事前验尸、截停举证句、decision journal、second-order thinking | 十步流程节、九档节、配工具节 |
| 装进 AI 的思考 Skill | AI Skill、Agent Skill、Claude Code Skill、WorkBuddy Skill | thinking skills、agent skills、claude skills mental models、prompt 工程、skill marketplace | 快速开始节、AI Skill 节、SKILL.md、README.en |
| 岗位思维 / 行业经验 | 岗位经验、运营转化漏斗、用户生命周期、留存曲线 | 用户思维、RFM、NPS、私域运营、客户成功、供应链、财务 BP、SaaS metrics | 岗位经验地图节、卡库 |
| 离线 / 单文件工具 | 单文件、离线网页、不联网、single-file HTML | 零依赖、本地、second brain、个人方法论、知识库、offline decision tool | 首段、14 页总控一览、目录结构、README.en |
| 同类型工具检索 | 思维模型工具、思考工具库、thinking toolkit | mental models tool、thinking tools list、decision toolkit | 关键词节、本文件 |

原则：**词只放在有真实内容支撑的位置**，不堆砌；每个词最终都指向一个可验证的东西（在线页 / Release zip / `lookup.py` 命令 / 矩阵条目）。

## 2. 这些词下现在能搜到什么（曝光位一览）

只记录「该词下排在前面的结果属于哪类入口」，用来决定我们去哪里露脸，不评价这些项目本身。

| 入口类型 | 该词下的常见结果（调研快照） | 对我们的曝光含义 |
|---|---|---|
| A. 思维模型 / 思考方法 Skill 仓库 | `tjboudreaux/cc-thinking-skills`（1841★）、`Hoodas101/thinking-models`、`human-avatar/skills-for-humanity`（258★）、`danium/lateral-thinking`（346★）、`smixs/creative-director-skill`（375★）、`gcamilo/management-consulting`（151★）、`cyperx84/claude-skills-mental-models`（25★）、`darnoux/mental-models-os`（23★）、`product-on-purpose/thinking-framework-skills`（34★）；直接做「芒格 100」的小仓库（`jinhuaiqun/munger-mentalmodels`、`Jasonsey/MungerGPT`、`Angrycain/munger-mental-models`、`julyasd123/lew-decision-system`，2–4★ 量级） | 「mental models / thinking skills / 芒格 100」是**高频搜索词**，词面拥挤；能进前排的是仓库名与 About 里直接带这些词、且 README 首屏能读懂的项目 → 我们的仓库名、Description、Topics、首段要覆盖这些词 |
| B. 人物 / 内容蒸馏 Skill | `alchaincyf/nuwa-skill`（约 41k★；目录页显示 36.7k）、`titanwings/distilly`、`virgiliojr94/book-to-skill`（37.1k★）、`kangarooking/cangjie-skill`（11.9k★）、`nuwa-skills/awesome-nuwa`（563★）、`mliu98/awesome-human-distillation`（758★） | 「蒸馏 / 某某人思维」是大流量词，但语义指向「换视角」；我们只在技能目录与话题标签层面借词（`thinking-models`、`agent-skills`），标题不往这里靠 |
| C. 第二大脑 / 知识库 | `khoj-ai/khoj`（38.5k★）、`AgriciDaniel/claude-obsidian`（17.4k★）、`eugeniughelbur/obsidian-second-brain`（5.8k★） | 「second-brain」「personal-knowledge-management」是大词，适合放在 Topics 与关键词节的长尾位，不占首段 |
| D. awesome 列表 / 合集 | `ComposioHQ/awesome-claude-skills`（82k★）、`sickn33/agentic-awesome-skills`（55k★）、`travisvn/awesome-claude-skills`（16k★）、`BehiSecc/awesome-claude-skills`（10.5k★）、`heilcheng/awesome-agent-skills`（6.5k★）、`libukai/awesome-agent-skills`（5.2k★，中文）、`hesreallyhim/awesome-claude-code`（60.9k★）、`github/awesome-copilot`（42.5k★） | 这些是**搜索前排的流量入口**，也是新仓库最现实的曝光来源：提交收录 PR 比抢大词排名见效快 |
| E. Skill 目录站与思维工具站 | [skills.dawsondx.top](https://skills.dawsondx.top/)、[ai-powered.com/skills](https://ai-powered.com/skills/mental-models)、[untools.co](https://untools.co/)、[zenofthinking.com](https://zenofthinking.com/) | 独立站承接「thinking tools / mental models」的站外搜索；可提交收录，也是英文长尾词的来源（如 `mental models cheat sheet`、`decision making framework`） |

## 3. 关键词已放置的位置（站内曝光位）

| 位置 | 权重 | 现状 |
|---|---|---|
| 仓库名 `L1mind` + 标题 `L1 思考执行体系 · L1mind` | 高 | 中文名 + 英文名并列，命中「思考执行体系」与 `l1mind` 两个词 |
| About · Description | 最高 | 见 `docs/growth-playbook.md` 第 2 节（以 GitHub 实际设置为准） |
| About · Website | 高 | `https://gooooddayy.github.io/L1mind/`，权重回流 Pages |
| Topics（20 个） | 高 | 大词（`mental-models` `decision-making` `ai-agent`）+ 精准词（`munger-mental-models` `claude-skills` `workbuddy`）混搭 |
| README 首段 / 首屏 | 高 | 一句价值 + 规模数字（1547 件）+ 徽章（Pages / Release） |
| README 目录锚点 | 中 | 覆盖 6 类搜索意图的二级标题，利于搜索结果摘要抓取 |
| README 关键词节 | 中 | 中英双语长尾词一行流，补正文没自然出现的词 |
| 多语言 README（EN / JA / KO / ES） | 中 | 承接英文与日韩西语搜索，顶部语言导航互链 |
| SKILL.md `description` | 中 | 触发词表（该不该 / 要不要 / 选哪个 / should I / which one …），被 Agent 与目录站检索 |
| Release 标题与正文 | 中 | 标题带「1547 件思考工具」等词；zip 直链可被外部引用 |
| Pages 首页（14 页总控） | 中 | 可被搜索引擎收录的静态页 |

## 4. 站外曝光顺序（低成本 → 高成本）

| 顺序 | 渠道 | 动作 | 看什么 |
|---|---|---|---|
| 1 | GitHub Topics | 已设 20 个 topics；保持仓库公开、README 完整、About 字段不丢 | 是否出现在 topic 列表与相关推荐 |
| 2 | awesome 列表 PR | 向 `awesome-claude-skills`、`awesome-agent-skills`、`awesome-claude-code`、`awesome-mental-models` 提交收录 PR（一句话介绍 + 链接） | 收录数、PR 带来的 stars / clone |
| 3 | Skill 目录站 | 向 skills.dawsondx.top、ai-powered.com 提交 | 目录页引荐流量 |
| 4 | 中文社区 | 少数派 / 即刻 / 知乎 / V2EX 发「我做了个给 AI 用的思考执行 Skill」帖 | 首批种子用户与转发 |
| 5 | 英文社区 | Hacker News (Show HN)、Reddit r/ClaudeAI / r/mentalmodels、Product Hunt（英文 README 已就绪） | 破圈曝光 |
| 6 | Release 分发 | 每版发 Release + zip，标题带「L1mind Skill vX.Y.Z — 1547 件思考工具」 | 订阅通知、版本页收录、zip 下载数 |

## 5. 监测

- GitHub：stars / forks / watchers；Traffic → Referring sites、Popular content、Popular referrers。
- Release：各版本 zip 下载数。
- 搜索：GitHub 站内搜 `mental models skill`、`思维模型`、`thinking models`、`decision making framework`，看仓库是否进前 3 页；Google Search Console 收录后看对应查询词排名。

## 6. 数据来源

- GitHub Search API（2026-12-28）：`mental models`、`思维模型`、`芒格 思维模型`、`thinking models`、`thinking-skills`、`decision making framework`、`second brain`、`claude skills awesome`、`agent skills awesome`、`workbuddy skill`、`problem-solving skill claude`、`cognitive-bias`、`mental-models in:name`。
- skills.dawsondx.top/guides/mind-distillation（2026-12-28）
- ai-powered.com/skills/mental-models（2026-12-28）
- untools.co、zenofthinking.com（2026-12-28）
- 仓库内实测：`python scripts/lookup.py stats` → 1547 / 264 / 132 / 244

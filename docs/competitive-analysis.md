# L1mind 竞品分析与调研

> 调研日期：2026-12-28 ｜ 方法：GitHub Search API（按 stars 排序，多组中英文关键词）+ 技能目录站（skills.dawsondx.top、ai-powered.com）+ 思维工具站点（untools.co、zenofthinking.com）交叉核对。星数为调研时点快照，会变动。

## 1. 市场地图：L1mind 落在哪一格

相关项目分五层，L1mind 横跨「思维模型工具库」与「Agent Skill」两层，并把「执行协议」与「岗位经验」作为差异点。

| 层 | 代表项目 | 规模信号 | 它们强在哪 | 缺口（L1mind 的机会） |
|---|---|---|---|---|
| A. 思维模型 / 批判性思维 Skill | `tjboudreaux/cc-thinking-skills`（1841★）、`Hoodas101/thinking-models`、`human-avatar/skills-for-humanity`（258★）、`danium/lateral-thinking`（346★）、`smixs/creative-director-skill`（375★）、`gcamilo/management-consulting`（151★）、`cyperx84/claude-skills-mental-models`（25★）、`darnoux/mental-models-os`（23★）、`product-on-purpose/thinking-framework-skills`（34★） | 单 skill 几十到几百 ★ | 轻、装法简单、聚焦「让 AI 用模型分析」；Hoodas101 有深度分级 L0–L3、证据等级、决策日志 | 工具规模小（21–77 个）；没有「选器预算」（1 主 1 备 1 验）；没有完整流程闸门；没有岗位经验；没有离线网页 |
| B. 人物 / 内容思维蒸馏 Skill | `alchaincyf/nuwa-skill`（约 41k★；目录页显示 36.7k）、`titanwings/distilly`、`virgiliojr94/book-to-skill`（37.1k★）、`kangarooking/cangjie-skill`（11.9k★）、`nuwa-skills/awesome-nuwa`（563★）、`mliu98/awesome-human-distillation`（758★） | 头部 1–4 万 ★ | 传播力极强：把「某个人 / 某本书」蒸馏成可调用 Skill，标题有故事性 | 本质是「换视角」，不是「选工具 + 做决定」；无结构化的流程门与质检；无工具库存 |
| C. 第二大脑 / 知识库 | `khoj-ai/khoj`（38.5k★）、`AgriciDaniel/claude-obsidian`（17.4k★）、`eugeniughelbur/obsidian-second-brain`（5.8k★） | 千到万 ★ | 长期记忆、检索、笔记沉淀 | 是「记忆」而非「决策协议」；不解决「当前这个决定怎么定」 |
| D. 目录 / 合集 | `ComposioHQ/awesome-claude-skills`（82k★）、`sickn33/agentic-awesome-skills`（55k★）、`travisvn/awesome-claude-skills`（16k★）、`BehiSecc/awesome-claude-skills`（10.5k★）、`heilcheng/awesome-agent-skills`（6.5k★）、`libukai/awesome-agent-skills`（5.2k★，中文）、`hesreallyhim/awesome-claude-code`（60.9k★）、`github/awesome-copilot`（42.5k★） | 万 ★ 级 | 流量入口；新项目的冷启动渠道 | 只收链接；L1mind 需要挤进这些列表拿曝光 |
| E. 非 GitHub 产品 | [untools.co](https://untools.co/)（精选思维工具，英文，无 Agent）、[zenofthinking.com](https://zenofthinking.com/)（模型 + 在线小工具 + 存储）、[ai-powered.com/skills](https://ai-powered.com/skills/mental-models)（Skill 目录站） | 独立站 | 可视化好、交互轻、SEO 成熟 | 没有「流程 + 门 + 预算」；不接 Agent；中文缺位 |

补充：直接做「芒格 100 / 多元思维模型」的小仓库很多（`jinhuaiqun/munger-mentalmodels`、`Jasonsey/MungerGPT`、`Angrycain/munger-mental-models`、`julyasd123/lew-decision-system`），但都在 2–4 ★量级——说明**「芒格 100」是搜索词、不是护城河**；护城河在「怎么用」。

## 2. 逐项对比矩阵

| 维度 | L1mind | cc-thinking-skills | thinking-models (Hoodas101) | nuwa-skill | claude-skills-mental-models | untools.co |
|---|---|---|---|---|---|---|
| 工具 / 模型规模 | **1561 件** + 229 张 23 格卡 | 28 个 skill | 77 模型 + 偏误速查 | 蒸馏任意人物 | 21 个模型 | 数十个 |
| 分类体系 | **6 层 × 6 用途 × 领域出身**，跨行取用 | 按 skill 主题 | 按深度 L0–L3 + 领域文档 | 按人物 | 按领域 | 按用途标签 |
| 选器机制 | **1 主 1 备 1 验，非同源、备不是验**；先扫全再落单 | 挑 1–3 个 | 限 1–5 个 | 人物视角 | 跨领域 2–4 个 | 无 |
| 流程与闸门 | **十步 + 01.5 / 收敛门 C / 05 三态 + 截停举证句** | 反方检验 | 有协议、决策日志 | 无 | 无 | 无 |
| 输出规范 | **L1/L2/L3 + 容量上限 + 验收四勾** | 有模板 | 自然行文、不报编号 | 人物口吻 | 无 | 无 |
| 岗位经验 | **57 岗位 / 7 族 / 221 条，按偏转化 / 留存 / 效率 / 风控** | 无 | 无 | 无 | 无 | 无 |
| 形态 | **单文件离线网页（14 页）+ Skill（双载体）** | Skill 集合 | Skill + 脚本 | Skill | 纯 Markdown | 网站 |
| 数据质检 | 卡库 23 格 + 校验脚本 + 8 类 kind 口径 | 有 eval | 证据等级、check 脚本 | 无 | 有出处 | 无 |
| 中文 / 本地生态 | **原生中文**，适配 WorkBuddy 技能目录 | 英文 | 中文 | 中文 | 英文 | 英文 |

## 3. 竞品做得比我们好的地方（必须学）

1. **传播标题与「一句话钩子」**：nuwa 用「蒸馏任何人的思维」讲清价值；L1mind 的 README 首屏需要同样直白的钩子（已改为「把想清楚拆成 10 步可验收的流程」并前置）。
2. **一键安装**：头部项目普遍给 `npx skills add …` / `curl … | bash` / `git clone`。L1mind 当前只有 zip 下载；Roadmap 应加 `install.sh` / `npx skills add gooooddayy/L1mind`。
3. **深度分级（Hoodas101 的 L0–L3）**：日常小事别上重协议——L1mind 的 V1 已对应，但 README 要更显眼地讲「日常 3–10 分钟、大事才上 V3」。
4. **证据等级标注**：Hoodas101 给模型标证据等级，建立信任；L1mind 可在矩阵加 `证据等级` 字段（Roadmap）。
5. **目录站收录**：ai-powered.com、skills.dawsondx.top 这类目录会带流量；提交 L1mind 到这些目录与 awesome 列表。
6. **故事化**：star 增长靠「转发理由」。L1mind 的转发句建议：「我给 AI 装了一个会先定档、再 1 主 1 备 1 验选工具、还会拦我提前收手的 skill」。

## 4. L1mind 的护城河（别人短期内不会做的）

1. **库存 × 选器的结合**：1561 件按 6 层 × 6 用组织，选器有预算与制衡（1 主 1 备 1 验、非同源、备不是验）。多数竞品只有「模型清单」或「分析提示词」，没有「选哪件、为什么不是另一件、怎么证伪」。
2. **流程闸门与防误截**：01.5 委托确认、04A 发散不设上限、收敛门 C、05 三态、截停举证句。把「别过早收敛」和「别静默截断」写进程序，而不是靠语气。
3. **岗位经验地图**：57 岗位 / 7 族 / 221 条，明说「同一条链路，偏转化 vs 偏留存」。这是竞品（英文为主、偏个人决策）没有的中文职场内容资产。
4. **双载体**：非 AI 用户可直接用单文件网页；AI 用户装 Skill；离线、不联网、规则存在本机。
5. **自检数据**：矩阵 / 卡库 / 规则中心的数字与字段有校验口径（l/f/x/d 0 差异、kind 8 类、6×6 无空格），可复现、可审计。

## 5. 威胁与风险

| 风险 | 说明 | 应对 |
|---|---|---|
| 头部目录效应 | awesome 列表与 nuwa 级别项目占据搜索前排 | 主动提交 awesome 列表 PR；用「Munger 100｜岗位经验｜1主1备1验｜单文件」长尾词 |
| 同质化模仿 | 「思维模型 Skill」门槛低，易被复制 | 强调可验证差异：1561 件可检索库存 + 校验 + 岗位地图 + 离线单文件 |
| AI 味信任问题 | 用户怀疑「又是套壳 prompt」 | README 放预览图、命令输出、统计数字、版本迭代与踩坑记录 |
| 平台绑定 | Skill 目录按宿主（WorkBuddy / Claude Code 等）不同 | 保留 SKILL.md 通用格式 + 纯文本 lookup.py（零依赖），同时支持任意 Agent |

## 6. 定位一句话

> **给愿意认真想清楚的人：一个离线可开的 14 页思考总控 + 一个会让 AI「先定档、再 1 主 1 备 1 验选工具、最后拦你提前收手」的 Skill；1561 件工具，57 个岗位经验。**

## 7. 下一步（Roadmap 建议）

- [ ] `install.sh` / `npx skills add gooooddayy/L1mind` 一键安装
- [ ] 英文版 README / 英文 index（进 HN、Product Hunt、r/ClaudeAI）
- [ ] 矩阵增加「证据等级」字段（A 实验支撑 / B 案例共识 / C 隐喻框架）
- [ ] A 档 12 张岗位解剖卡 + 4 张通用骨干卡（转化漏斗 / 用户生命周期 / RFM / NPS）
- [ ] `docs/` 增加 3 张页面 GIF 演示（首屏 → 矩阵检索 → 规则中心）
- [ ] 向 awesome-claude-skills、awesome-agent-skills、awesome-claude-code、awesome-mental-models 提交 PR

## 8. 数据来源

- GitHub Search API（2026-12-28）：`mental models`、`思维模型`、`芒格 思维模型`、`thinking models`、`thinking-skills`、`decision making framework`、`second brain`、`claude skills awesome`、`agent skills awesome`、`workbuddy skill`、`problem-solving skill claude`、`cognitive-bias`、`mental-models in:name`。
- skills.dawsondx.top/guides/mind-distillation（2026-12-28）
- ai-powered.com/skills/mental-models（2026-12-28）
- untools.co、zenofthinking.com（2026-12-28）
- 仓库内实测：`python scripts/lookup.py stats` → 1561 / 266 / 132 / 229

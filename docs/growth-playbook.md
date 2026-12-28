# L1mind 曝光与关键词作战表（GitHub 站内 SEO）

> 目标：让「找思维模型 / 决策框架 / AI 思考 Skill」的人，在 GitHub 站内搜索、GitHub Topics、Google/Bing 结果页里都能撞到 L1mind。
> 原则：**关键词只放在有真实内容支撑的位置**，不堆砌；每个入口都指向一个可验证的东西（在线页、Release zip、查询命令）。

## 1. 搜索意图 → 关键词 → 落点

| 搜索意图（用户在搜什么） | 主关键词 | 长尾关键词 | README 落点 |
|---|---|---|---|
| 找思维模型清单 | 思维模型、mental models、thinking models | 查理芒格 100 个思维模型、多元思维模型、Munger 100 mental models、认知偏差 checklist | 标题、首段、矩阵节、Keywords 节、English 版 README |
| 找决策 / 分析流程 | 决策框架、决策流程、decision-making framework、problem-solving framework | 决策日志、二阶思考、归零风险、红队、事前验尸、截停举证句 | 十步流程节、九档节、配工具节 |
| 找能装进 AI 的思考 Skill | AI Skill、Agent Skill、Claude Code Skill、WorkBuddy Skill | thinking skills、agent skills、claude skills mental models、prompt 工程 | 快速开始节、AI Skill 节、English 版 README |
| 找岗位打法 / 行业经验 | 岗位经验、运营转化漏斗、用户生命周期、留存曲线 | 用户思维、RFM、NPS、私域运营、客户成功、供应链、财务 BP | 岗位经验地图节 |
| 找离线 / 单文件工具 | 单文件、离线网页、不联网、single-file HTML | 零依赖、本地、second brain、个人方法论、知识库 | 首段、14 页总控一览、目录结构、English 版 README |
| 找同类项目对比 | 思维模型工具、思考工具库 | untools 替代、thinking toolkit | 差异句（14 页总控一览之后）、docs/competitive-analysis.md |

## 2. 仓库元信息（About 栏，站内 SEO 权重最高）

| 字段 | 已设置值 | 说明 |
|---|---|---|
| Description | `L1mind（L1 思考执行体系）— single-file offline 14-page thinking & decision system + AI agent skill: 1561 mental models / thinking tools in a 6-layer×6-use matrix, 229 anatomy cards, 57-role playbooks, 9 tiers, 1 primary + 1 backup + 1 verifier. 单文件离线思维模型/决策流程网页 + AI Skill，含思维模型、认知偏差、决策框架、岗位经验。` | 中英双语；前 80 字符放最核心的词（thinking / decision / mental models / AI agent skill） |
| Website | `https://gooooddayy.github.io/L1mind/` | 指向 Pages，权重回流 |
| Topics（20 个上限） | `mental-models` `thinking-models` `thinking-tools` `decision-making` `decision-framework` `cognitive-bias` `problem-solving` `second-brain` `munger-mental-models` `ai-agent` `agent-skills` `claude-skills` `workbuddy` `skill` `prompt-engineering` `knowledge-base` `personal-knowledge-management` `chinese` `offline` `single-file-html` | 混合「大词」（mental-models 2k+ 仓库）+「精准小词」（munger-mental-models、claude-skills、workbuddy），大小词搭配更容易进 Topics 榜单 |
| Releases | `v1.4.0` 带 `l1mind-skill-v1.4.0.zip` | Release 标题与正文带关键词；zip 直链可被外部引用 |

## 3. README 关键词布局（已落地）

1. **首行标题**：`# L1 思考执行体系 · L1mind` —— 中文名 + 英文名并列，两个搜索词都命中仓库名。
2. **首段加粗句**：先给价值（「把想清楚拆成 10 步可验收的流程」）+ 规模数字（1561 件），再给关键词。
3. **徽章**：GitHub Pages（指向在线页）/ Release（指向 v1.4.0 附件）—— 徽章同时是导航与关键词；规模数字 1561 / 229 / 57 放在首段与正文。
4. **目录**：15 个二级标题覆盖 6 类搜索意图，GitHub 自动生成锚点目录，利于 Google 抓取片段。
5. **差异句**：14 页总控一览后用一句话点明五件套差异，详细对比放 `docs/competitive-analysis.md`。
6. **关键词节**：中英双语关键词一行流，覆盖 README 正文没自然出现的长尾词（不反复堆砌）。
7. **多语言 README**：中文主文件 `README.md`（默认显示）+ `README.en.md` / `.ja.md` / `.ko.md` / `.es.md`，顶部语言导航互链，承接英文与日韩西语搜索。
8. **`docs/competitive-analysis.md`、`docs/growth-playbook.md`**：给外部引用与二次传播提供内容。

## 4. 站外曝光顺序（从低成本到高成本）

| 顺序 | 渠道 | 动作 | 预期 |
|---|---|---|---|
| 1 | GitHub Topics | 已设 20 个 topics；保持仓库公开、README 完整 | 进入 topic 列表与相关推荐 |
| 2 | awesome 列表 PR | 向 `awesome-claude-skills`、`awesome-agent-skills`、`awesome-mental-models` 等提交收录 PR（一句话介绍 + 链接） | 长期自然流量 |
| 3 | Skill 目录站 | 向 skills.dawsondx.top、ai-powered.com 等目录提交 | 垂直流量 |
| 4 | 中文社区 | 少数派 / 即刻 / 知乎 / V2EX 发「我做了个给 AI 用的思考执行 Skill」帖 | 首批种子用户 |
| 5 | 英文社区 | Hacker News (Show HN)、Reddit r/ClaudeAI / r/mentalmodels、Product Hunt | 破圈曝光（需先有英文 README 与 GIF） |
| 6 | Release 分发 | 每个版本发 Release + zip，标题写「L1mind Skill vX.Y.Z — 1561 件思考工具」 | 订阅者通知 + 版本页收录 |

## 5. 发布检查清单（每次发版）

- [ ] `lookup.py stats` 数字与 README / SKILL.md 一致（1561 / 266 / 132 / 229）
- [ ] `index.html`、根目录 `思考执行体系·单文件总控.html` 与 `skills/l1mind/assets/思考执行体系·单文件总控.html` 三者同 MD5
- [ ] 重新打包 `dist/l1mind-skill-vX.Y.Z.zip`（内部顶层目录必须是 `l1mind/`），解压到无主文件的目录跑通 `route` / `stats` / `versions`
- [ ] 两个 `SKILL.md` 的 `version` 与 `dist/` 文件名、徽章、Release 标签一致
- [ ] `docs/validation.md` 自检记录随版本更新
- [ ] 更新 README 版本迭代记录与徽章版本号
- [ ] 新建 Release、上传 zip、正文写清「新增 / 修复 / 破坏性变更」
- [ ] 检查 Pages 首页可打开、14 页切换正常
- [ ] 检查 About 栏 description / website / topics 未丢

## 6. 衡量指标（每周看一次）

- GitHub：stars、forks、watchers、Traffic → Referring sites / Popular content
- Pages：访问量（可用外部统计）
- Release：zip 下载次数
- 关键词：Google Search Console 收录后看 `mental models skill`、`思维模型 网页`、`决策 流程 skill` 等词是否进前 50

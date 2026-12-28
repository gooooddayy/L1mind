# L1 思考执行体系 · L1mind

**一个不联网的单文件网页 + 一个 AI Agent Skill：把「想清楚」拆成 10 步可验收的流程，并自带 1561 件思考工具库存。**

> 先定档 → 再定性 → 选流程 → 配工具（1 主 1 备 1 验）→ 发散 → 收敛门 → 执行 → 防错门 → 三层输出。  
> 不是把分析做满、把工具用全，而是**有边界地辅助思考**。

[![GitHub Pages](https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E4%BD%93%E9%AA%8C-GitHub%20Pages-1f5fa8)](https://gooooddayy.github.io/L1mind/)
[![Release](https://img.shields.io/badge/release-v1.3.0-b0432c)](https://github.com/gooooddayy/L1mind/releases)
[![Tools](https://img.shields.io/badge/tools-1561%20%E4%BB%B6-16273d)](#1561-件工具矩阵6-层--6-用)
[![Cards](https://img.shields.io/badge/cards-229%20%E5%BC%A0-16273d)](#1561-件工具矩阵6-层--6-用)
[![Roles](https://img.shields.io/badge/roles-57%20%E4%B8%AA%E5%B2%97%E4%BD%8D-16273d)](#岗位经验地图)
[![Single File](https://img.shields.io/badge/single--file-HTML%20%C2%B7%20offline-1b6b4a)](#快速开始)

**语言**：简体中文（主）· English（[见文末](#english)）  
**在线打开**：<https://gooooddayy.github.io/L1mind/> ｜ **下载即用**：[`index.html`](index.html)（1.3 MB，双击打开，无需联网） ｜ **AI Skill 下载**：[`dist/l1mind-skill-v1.3.0.zip`](dist/l1mind-skill-v1.3.0.zip)

---

## 目录

- [它解决什么问题](#它解决什么问题)
- [快速开始](#快速开始)
- [十步流程：0 → 06](#十步流程0--06)
- [九档定档 V1–V9](#九档定档-v1v9)
- [1561 件工具矩阵：6 层 × 6 用](#1561-件工具矩阵6-层--6-用)
- [配工具：1 主 1 备 1 验](#配工具1-主-1-备-1-验)
- [岗位经验地图：57 个岗位 × 7 大族](#岗位经验地图)
- [AI Skill：装进 WorkBuddy / Agent 就能查](#ai-skill装进-workbuddy--agent-就能查)
- [14 页总控一览](#14-页总控一览)
- [与同类项目对比](#与同类项目对比)
- [版本迭代记录](#版本迭代记录)
- [关键词 · Keywords](#关键词--keywords)
- [目录结构](#目录结构)
- [授权 License](#授权-license)
- [English](#english)

---

## 它解决什么问题

| 常见困境 | L1mind 的机制 |
|---|---|
| 一上来就想方案，问题本身没定性 | **0 段定档 + 01 定性七栏**（事实 / 假设 / 待补三分开），先判赌注、可逆性、归零暴露 |
| 工具很多，但总用错、或只依赖一个 | 矩阵按「用途列 × 层级」跨行取，**1 主 1 备 1 验互补制衡**：备防前提破，非同源验防自证 |
| 还没想够就急着下结论 | **04A 发散不设上限、禁打分 → 收敛门 C → 04B 收敛执行** |
| 提前收手、降档不写理由 | 必须写**截停举证句**：「再往下做 X，也不会改变 Y，因为 Z」 |
| 结论越写越长、没人看 | 06 强制 **L1 决定句 / L2 依据与反方 / L3 留痕**三层输出，超容量一律降层 |
| AI 给一堆“正确废话” | Skill 里写死口径：先定档、先扫全再落单、每一步要留纸面产出、工具只出中间物、决定句由人写 |

## 快速开始

**方式一 · 在线打开（零安装）**  
<https://gooooddayy.github.io/L1mind/>

**方式二 · 本地单文件（离线、可分享、无外部依赖）**  
下载 [`index.html`](index.html) → 双击用浏览器打开。14 页全部内嵌在一个文件里，换页、全库检索、导出、打印都能用；规则存在本机浏览器（`localStorage['wb_rules_v1']`）。

**方式三 · 安装 AI Skill（WorkBuddy / 同类 Agent Skills）**

```bash
# 1) 下载并解压
#    dist/l1mind-skill-v1.3.0.zip  → 解压后得到 l1mind/ 文件夹
# 2) 放到技能目录（Windows）
#    C:\Users\<用户名>\.workbuddy\skills\l1mind\
#    目录内应有：SKILL.md、scripts\lookup.py、assets\思考执行体系·单文件总控.html
# 3) 重启 WorkBuddy，技能列表出现「L1思考执行体系（l1mind）」
# 4) 验证（可选）
python scripts/lookup.py stats
# → 矩阵条目：1561 ｜ 带 x 跨层：266 ｜ 主领域：132 ｜ 解剖卡：229
```

装好后直接问它：「帮我按 L1 的流程分析一下该不该换工作」「用 lookup 查一下和留存有关的工具」。

## 十步流程：0 → 06

```
0 段定档 → 01 定性 → 01.5 委托确认 → 02 选流程 → 03 配工具
        → 04A 发散 → 收敛门 C → 04B 收敛执行 → 05 防错门三态 → 06 输出
```

| 步骤 | 做什么 | 产出 / 过关 |
|---|---|---|
| **0 段定档** | 判赌注、可逆性、归零暴露、主优化，从 V1–V9 选一档 | 档位；定档不设时限（唯 V4 可先可逆止血） |
| **01 定性** | 七栏问题卡：情况 / 目标差距 / 问题类型 / 约束 / 可逆性与代价 / 交付物 / 验收与信息缺口 | 问题卡 |
| **01.5 委托确认** | F01–F12：为谁做、反目标、优先级序、硬边界、输出契约、裁决参照 | 锁定 F07 / F03 / F04 |
| **02 选流程** | 三接口物：主优化目标 / 时间盒 / 工具预算；步骤接口表 | 流程卡 |
| **03 配工具** | 先扫全候选池 → 锁主用途列 → 跨行取 1 主 1 备 1 验 → 配器三格 → 接口与预算验 | 工具表（每步 ≤3 件，仅 04B） |
| **04A 发散** | 铺选项池与评价标准；不设工具件数上限、禁打分 | 选项池 |
| **收敛门 C** | 判「发散是否足够」；不过门继续发散 | 足够才进 04B |
| **04B 收敛执行** | 按工具表逐行落地，每步必须有中间物 | 中间物 |
| **05 防错门** | 三态分流：真错误 → 最小重做；未完成 → 回补；可接受 → 放行并标注 | 放行标注 |
| **06 输出** | L1 结论 / L2 依据 / L3 留痕，路径回放，验收四勾 | 三层输出 |

**三道硬规则**：工具预算仅约束 04B（1 主 1 备 1 验，最多 3 件）；冲突仲裁序「硬底线 ＞ 主优化 ＞ 速度」；归零风险一票否决（只停下注动作，不作废已做分析）。

## 九档定档 V1–V9

| 档 | 名称 | 主优化 | 何时用 |
|---|---|---|---|
| V1 | 轻量快诊版 | 时效与低成本 | 日常可逆小决定，3–10 分钟 |
| V2 | 完整版 · 六段闭环 | 正确性与可交付 | 有交付物的项目 / 方案 / 研究（默认主档） |
| V3 | 性能版 · 红队全链路 | 稳健与下行保护 | 不可逆、大额、可能归零 |
| V4 | 应急止损版 | 生存与止损速度 | 危机正在发生，先可逆止血 |
| V5 | 探索版 · 双钻漏斗 | 学习速度与可选性 | 方向不明、要新东西 |
| V6 | 共识协同版 | 共识与可执行 | 多方、有分歧、要落地 |
| V7 | 合规审计版 | 可解释、可追溯、可举证 | 强监管、会被追责 |
| V8 | 标准作业版 | 吞吐、成本与一致性 | 高频重复、要一致 |
| V9 | 复盘校准版 | 学习与校准 | 事后复盘、校准判断 |

## 1561 件工具矩阵：6 层 × 6 用

**行是抽象度与成本刻度，列才是功能；领域只是出身索引。**

| 层 | 名字 | 回答的问题 | 条目数 |
|---|---|---|---|
| L1 | 元层 · 范式 | 凭什么相信 | 124 |
| L2 | 判断层 · 心智模型 | 怎么想 | 326 |
| L3 | 结构层 · 框架 | 怎么摆开 | 322 |
| L4 | 流程层 · 方法 | 按什么顺序做 | 318 |
| L5 | 算式层 · 模型 | 算得出数 | 316 |
| L6 | 操作层 · 清单与动作 | 现在做什么 | 155 |

- 横轴 6 个用途列：`解释 / 拆解 / 生成 / 选择 / 防错 / 警示`；一件工具可挂多列；跨层兼挂（`x`）266 件。
- **1561 件** = 通用工具 / 模型 1340 条（含查理·芒格 100 个思维模型中补入的 36 条：效率思维、时光机、九屏幕分析、非共识、耗散结构理论、递弱代偿、局部最优与全局最优、断裂点理论、获得性偏差 等）＋ 岗位经验 221 条。
- **229 张 23 格解剖卡**：前提、边界、失效条件、语义 / 推论 / 隐含假设 / 价值含义、使用成本、检验标准——与矩阵 层 / 用途列 / 领域 / 兼层 0 差异。
- 卡库类型统一 8 类规范值：概念隐喻 / 思维模型 / 分析框架 / 方法论 / 决策框架 / 检查清单 / 形式化模型 / 元层·范式（伞形术语）。

## 配工具：1 主 1 备 1 验

- **扫全**：按用途列 + 层级全量扫候选池（不设上限、不做取舍）——「过一遍」是为了挑，不是全用。
- **落单（仅 04B）**：**主**（担本步产出）／**备**（主前提破或资源不够时替换，不重复同一范式）／**验**（非同源检验，不得与主共用数据、偏误或考核链）。**备不是验**，三件互不同源。
- **现场只填三格**：前提与触发 / 怎么用 / 检验标准；接口接不上先补桥接件，**不堆第 4 件**。
- 反面清单：为已选工具找用途 / 按专业分块翻工具 / 主备验同源 / 把 3 件预算压到 04A / 只取不验 / 连续换主不留理由。

## 岗位经验地图

**57 个岗位 · 7 大族 · 221 条岗位打法**，全部先按工具字段（名称 / 层级 / 用途列 / 领域 / 一句话解析）进矩阵，领域前缀 `岗位·`；岗位地图页再做视图。

| 岗族 | 条目 | 代表岗位 |
|---|---|---|
| 增长运营 | 54 | 投放优化师、电商运营、直播运营 / 主播、内容运营、私域运营、社群运营、活动运营、渠道分销、品牌市场 |
| 销售服务 | 31 | 大客户销售 KA、电话 / 在线销售、门店导购、店长 / 督导、客户成功 CSM、客服主管、财富顾问、房产经纪、汽车 4S 顾问 |
| 产品研发 | 27 | C 端 / B 端产品经理、用户研究、交互 / 视觉设计、数据分析师、项目经理、研发工程师、测试 / 运维 / 安全 |
| 交付制造 | 24 | 供应链计划、采购、仓储物流、生产管理、质量管理、设备 / EHS、工程项目 |
| 职能风控 | 33 | 财务会计、FP&A、资金 / 税务、审计内控、法务、HRBP / 招聘、培训 / OD、薪酬绩效 / 行政 |
| 研究决策 | 23 | 行业研究员、咨询顾问、战略企划、投资 PE / VC、信贷风控、保险核保理赔、定价 / 收益管理、交易 / 量化 |
| 行业专精 | 29 | 餐饮连锁、零售商超、酒店文旅、医疗护理、教育教培、法律房产汽车、游戏、农业能源政务 |

> 核心视角：**很多岗位其实是同一套功夫，只是一个偏转化、一个偏留存、一个偏效率、一个偏风控**。  
> 例：运营的转化漏斗＝销售的销售漏斗＝招聘的招聘漏斗；私域的生命周期营销＝客户成功的续约管理＝门店的复购召回。

## AI Skill：装进 WorkBuddy / Agent 就能查

`l1mind` Skill = `SKILL.md`（口径与用法）+ `scripts/lookup.py`（零依赖只读查询）+ `assets/`（总控快照，兜底数据源）。

```bash
python scripts/lookup.py stats                                  # 1561 / 266 / 132 / 229 + 6×6 + kind 分布
python scripts/lookup.py search 漏斗 --d 岗位 --limit 20         # 检索矩阵 + 卡库（★=有解剖卡）
python scripts/lookup.py pool --f 2 --l 4                        # 锁定主用途列后的跨行候选池
python scripts/lookup.py card "MVP 最小化可执行"                  # 23 格全文；无卡给矩阵条目 + 六步过检提示
python scripts/lookup.py versions                                # 九档默认配置
python scripts/lookup.py sync                                    # 主文件改后刷新 assets 快照
```

- 数据源优先级：`--html 路径` → 环境变量 `SZXT_HTML` → 主文件固定路径 → `assets/` 快照（换机器也能用）。
- 支持过滤：`--l 层`、`--f 用途列`、`--d 领域`（如 `--d 岗位` 查全部岗位条目）、`--limit`。

## 14 页总控一览

| # | 页面 | 作用 |
|---|---|---|
| ⓪ | 一页看全链路 | 十步链路 + 九档速览 + 硬规则 + 6×6 坐标 + 全页直达（默认首屏） |
| ① | 0 段定档 · 九档版本手册 | V1–V9 的适用、耗时、主优化、退出与避坑 |
| ② | 定性 · 选流程｜前端两闸 | 01 定性七栏 → 01.5 → 02 选流程 |
| ③ | 01.5 委托确认单 | F01–F12 边界、目标、输出对齐 |
| ④ | 配工具｜现场配器落单 | 锁用途列 → 1 主 1 备 1 验 → 配器三格 → 接口与预算验 |
| ⑤ | 思考工具全景矩阵 | 1561 件，6 层 × 6 用检索、筛选、跨行直达 |
| ⑥ | 工具解剖卡库 | 229 张 × 23 格说明书 |
| ⑦ | 工具解剖 · 标准动作与模板 | 入库质检 23 格表单 |
| ⑧ | 执行优化 · 冲突与互补图谱 | 工具冲突谁优先、怎么互补 |
| ⑨ | 执行 · 防错门｜防误截机制 | 04A → 收敛门 C → 04B → 05 三态 |
| ⑩ | 输出｜路径回放与自适应结构 | L1 / L2 / L3 三层输出 + 验收四勾 |
| ⑪ | 规则配置中心 · 不写死 | 改规则、导出导入、本机生效 |
| ⑫ | 岗位经验地图 | 57 岗位 × 7 大族：链路位置、偏转化 / 留存 / 效率 / 风控、同源岗位 |
| ⑬ | 系统手册 | 介绍 · 原理 · 功能 · 流程 · 结构 · 用法 · 边界提醒 · 版本迭代 · 踩坑 · 节点取舍 |

![总览页预览](docs/preview-overview.png)

## 与同类项目对比

| 项目 | 形态 | 工具规模 | 选器 / 预算机制 | 流程与闸门 | 岗位经验 | 离线网页 |
|---|---|---|---|---|---|---|
| **L1mind（本项目）** | 单文件网页 14 页 + AI Skill | **1561 件**（6 层 × 6 用）+ 229 张 23 格卡 | **1 主 1 备 1 验，非同源、备不是验**；04A 不设上限 | **十步 + 三道闸 + 三态 + 截停举证句** | **57 岗位 / 7 族** | **是（单 HTML）** |
| [tjboudreaux/cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills) | Claude Code 等 Skill 集合 | 28 个思维模型 skill | 按需挑 1–3 个 | 有反方 / 评估 | 无 | 否 |
| [Hoodas101/thinking-models](https://github.com/Hoodas101/thinking-models) | Agent Skill + 脚本 | 77 模型 + 偏误速查 | 深度分级 L0–L3、限 1–5 个 | 有协议、决策日志 | 无 | 否 |
| [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill) | 人物思维蒸馏 Skill | 蒸馏任意人物 | 人物视角切换 | 无执行门 | 无 | 否 |
| [cyperx84/claude-skills-mental-models](https://github.com/cyperx84/claude-skills-mental-models) | Markdown Skill | 21 个有出处模型 | 跨领域挑 2–4 个 | 无 | 无 | 否 |
| [untools.co](https://untools.co/) | 网页工具集 | 数十个思维工具 | 无 | 无 | 无 | 否 |

> 结论：同类项目多在「让 AI 多套几个模型」；L1mind 的差异是**工具库存 × 互补制衡的选器机制 × 带闸门的执行流程 × 岗位经验 × 单文件离线**五件套。完整竞品调研见 [docs/competitive-analysis.md](docs/competitive-analysis.md)，曝光与关键词打法见 [docs/growth-playbook.md](docs/growth-playbook.md)。

## 版本迭代记录

- **v1.3.0**（2026-12-28）新增 ⑬ 系统手册（10 节：介绍 / 原理 / 功能 / 流程 / 结构 / 用法 / 边界 / 版本 / 踩坑 / 节点取舍）；总控 14 页；Skill 1.3.0（`l1mind`）；双协议授权：代码 MIT + 内容 CC BY-NC-SA 4.0。
- **v1.2.0**（2026-12-28）补芒格 100 中体系无对应的 36 条（1304→1340）；新增岗位经验 221 条 / 57 岗位 / 7 族（→1561）；新增 ⓪ 总览、⑫ 岗位经验地图；卡库 kind 统一 8 类；补「扫全 / 落单」「备不是验」口径。
- **v1.1.0**（2026-12-27）清 21 条同物异名重复；删重复 `MVP 最小可行产品`；L2 `风险转移`→`群体冒险转移`；补 16 张卡 296 段标签；layer 动态生成；九档 tools 悬空名修正；建立 skill。
- **v1.0.0**（2026-12-26）11 页无损合并为单文件总控（矩阵 1326 / 卡库 230 / 规则中心）。

## 关键词 · Keywords

思维模型 · 思考工具 · 决策框架 · 决策流程 · 认知偏差 · 查理芒格 100 个思维模型 · 多元思维模型 · 问题分析 · 复盘 · 防错 · 校验清单 · 岗位经验 · 转化漏斗 · 用户生命周期 · 留存曲线 · 用户思维 · 运营 / 产品 / 销售 / 供应链 / 财务 / 法务 / 人力 / 投资 / 咨询 / 餐饮 / 零售 / 医疗 / 教育 / 游戏 岗位打法 · 单文件 · 离线网页 · 不联网 · 知识库 · 第二大脑 · 个人方法论 · AI Skill · WorkBuddy Skill · Claude Code Skill · Agent Skill · Prompt 工程

**English**: mental models · thinking models · thinking toolkit · decision-making framework · decision journal · cognitive bias checklist · problem-solving framework · second brain · personal knowledge base · AI agent skill · WorkBuddy skill · Claude Code skill · single-file HTML · offline · no dependencies · Chinese · Munger 100 mental models · role playbooks · operations funnel · retention curve · anatomy cards

## 目录结构

```
L1mind/
├─ index.html                              ← 总控网页（14 页内嵌，GitHub Pages 首页，1.3 MB 单文件）
├─ skill/
│  ├─ SKILL.md                             ← Skill 说明书（口径 + 用法 + 命令）
│  ├─ scripts/lookup.py                    ← 零依赖只读查询（stats/search/pool/card/versions/sync）
│  └─ assets/思考执行体系·单文件总控.html      ← 总控快照（与 index.html 同源）
├─ dist/
│  └─ l1mind-skill-v1.3.0.zip              ← Skill 打包（解压得到 l1mind/ 文件夹），已在 Release 发布
├─ docs/
│  ├─ competitive-analysis.md              ← 竞品分析与调研
│  ├─ growth-playbook.md                   ← 曝光 / SEO / 关键词作战表
│  ├─ preview-*.png                        ← 页面预览图
│  └─ social-preview-1280x640.png          ← 仓库分享封面（Social preview）
├─ LICENSE                                 ← 代码协议：MIT
├─ LICENSE-CONTENT                         ← 内容协议：CC BY-NC-SA 4.0
└─ README.md
```

## 授权 License

| 部分 | 覆盖范围 | 协议 |
|---|---|---|
| **代码** | `skill/scripts/lookup.py`、`index.html` 的脚本与样式 | [MIT](LICENSE) |
| **内容** | 矩阵 1561 件数据、229 张解剖卡、57 岗位经验、系统手册、页面文案、`skill/SKILL.md`、`docs/` 文档与预览图 | [CC BY-NC-SA 4.0](LICENSE-CONTENT) |

- **免费（非商业）**：个人学习、研究、非商业分享与修改 —— 须署名、注明是否改动、衍生作品按同协议共享。
- **需要商业授权**：企业内训、付费课程 / 社群、对外商业服务、SaaS 或商业产品集成 —— 到 [Issues](https://github.com/gooooddayy/L1mind/issues) 留言或通过 [@gooooddayy](https://github.com/gooooddayy) 联系。CC 授权是非独占的，著作权人可另行授权。
- **署名格式**：`L1mind · L1 思考执行体系 — https://github.com/gooooddayy/L1mind （CC BY-NC-SA 4.0）`
- 本项目为个人方法论文档与工具集，不构成投资、法律、医疗、心理等专业意见；重要决定请咨询相应专业人士。
- 单文件网页纯本地运行、不联网、不上传任何数据；规则只保存在你自己的浏览器里。

---

## English

**L1mind — a single-file, offline "Thinking-Execution System" + an AI agent skill.**

A 14-page, zero-dependency HTML (`index.html`, ~1.3 MB) plus an agent skill (`l1mind`) that turns "thinking clearly" into a 10-step, gate-checked process:

`0 tier → 01 define → 01.5 mandate → 02 choose flow → 03 arm tools (1 primary + 1 backup + 1 falsifier) → 04A diverge → Gate C → 04B converge → 05 error gate → 06 three-layer output`

**What's inside**

- **1561 thinking tools / models / role playbooks** in a 6-layer × 6-use matrix (explain · decompose · generate · choose · prevent-error · warn), incl. 36 missing Munger-100 models and **221 role playbooks across 57 roles in 7 families**.
- **229 anatomy cards** with 23 fields each (premises, boundaries, failure conditions, costs, verification criteria).
- **9 decision tiers (V1–V9)**, **1 primary + 1 backup + 1 non-corroborating verifier** (anti-misuse, anti-single-tool bias, anti-self-confirmation), a convergence gate that blocks premature stopping, a tri-state error gate, and a mandatory "stop-proof sentence".
- **57-role experience map**: roles share the same craft — some biased to conversion, some to retention, some to efficiency or risk control.
- **Zero-dependency lookup CLI** for agents: `stats / search / pool / card / versions / sync`.

**Try it**: <https://gooooddayy.github.io/L1mind/> · **Skill zip**: [`dist/l1mind-skill-v1.3.0.zip`](dist/l1mind-skill-v1.3.0.zip) · **Docs**: [competitive analysis](docs/competitive-analysis.md) · [growth playbook](docs/growth-playbook.md)

**License**: code [MIT](LICENSE) · content [CC BY-NC-SA 4.0](LICENSE-CONTENT). Personal / non-commercial use is free with attribution; commercial use (corporate training, paid courses, client work, SaaS or product integration) needs a separate commercial license — open an issue.

**Keywords**: mental models, thinking models, decision-making framework, cognitive bias checklist, second brain, AI agent skill, WorkBuddy skill, Claude Code skill, single-file HTML, offline, Chinese, Munger 100 mental models, role playbooks.

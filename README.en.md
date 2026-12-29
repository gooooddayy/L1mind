# L1mind — L1 Thinking & Execution System

[简体中文（主）](README.md) · **English** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

**An offline single-file web app + an AI agent skill: it turns "thinking it through" into a 10-step, gate-checked process — and ships with an inventory of 1547 thinking tools.**

> Tier first → define → choose flow → arm tools (1 primary + 1 backup + 1 independent verifier) → diverge → convergence gate → execute → error gate → three-layer output.  
> It is not about maximizing analysis or using every tool — it is **thinking with boundaries**.

[![GitHub Pages](https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E4%BD%93%E9%AA%8C-GitHub%20Pages-1f5fa8)](https://gooooddayy.github.io/L1mind/)
[![Release](https://img.shields.io/badge/release-v1.0.0-b0432c)](https://github.com/gooooddayy/L1mind/releases)

**Download the AI skill**: [`dist/l1mind-skill-v1.0.0.zip`](dist/l1mind-skill-v1.0.0.zip)

---

## Contents

- [What it solves](#what-it-solves)
- [Quick start](#quick-start)
- [The 10-step process](#the-10-step-process)
- [Nine tiers V1–V9](#nine-tiers-v1v9)
- [The 1547-tool matrix](#the-1547-tool-matrix)
- [Arming tools: 1 primary, 1 backup, 1 verifier](#arming-tools-1-primary-1-backup-1-verifier)
- [Role experience map](#role-experience-map)
- [AI skill](#ai-skill)
- [The 14-page control center](#the-14-page-control-center)
- [Version history](#version-history)
- [Keywords](#keywords)
- [Repository layout](#repository-layout)
- [License](#license)
- [English](#english)

---

## What it solves

| Common failure | How L1mind handles it |
|---|---|
| Jumping to solutions before the problem is framed | **Stage 0 tier calibration + 01 framing** (facts / assumptions / to-verify kept separate): stake, reversibility and ruin exposure come first |
| Plenty of tools, but the wrong one — or only one ever used | The matrix is queried across rows by "use column × layer", with a **1 primary + 1 backup + 1 verifier** rule: the backup covers a broken premise, the non-homologous verifier prevents self-confirmation |
| Concluding before thinking enough | **04A divergence: no cap, no scoring → convergence gate C → 04B convergent execution** |
| Stopping early or downgrading without saying why | A mandatory **stop-proof sentence**: "doing X next would not change Y, because Z" |
| Reports that grow longer and nobody reads | Stage 06 forces **L1 decision sentence / L2 evidence and dissent / L3 trace** — anything over capacity moves down a layer |
| AI handing out "correct platitudes" | The skill hard-codes the rules: calibrate tiers first, scan fully before arming, every step must leave a paper artifact, tools only produce intermediate objects, the decision sentence is written by the human |

## Quick start

**Install the AI skill (WorkBuddy / Agent Skills-compatible tools)**

```bash
# 1) Download and unzip
 #    dist/l1mind-skill-v1.0.0.zip  → yields l1mind/ folder
# 2) Put it in your skills directory (Windows)
#    C:\Users\<user>\.workbuddy\skills\l1mind\
#    Expected inside: SKILL.md, scripts\lookup.py, assets\思考执行体系·单文件总控.html (plus LICENSE and LICENSE-CONTENT)
# 3) Restart WorkBuddy — "L1思考执行体系（l1mind）" appears in the skill list
# 4) Verify (optional)
python scripts/lookup.py stats
```

Once installed, just ask: 「帮我按 L1 的流程分析一下该不该换工作」 (*"Walk me through whether I should change jobs, using the L1 process"*).

## The 10-step process

```
0 tier calibration → 01 framing → 01.5 mandate check → 02 choose flow → 03 arm tools
        → 04A diverge → convergence gate C → 04B converge → 05 error gate (three states) → 06 output
```

| Step | What happens | Output / pass condition |
|---|---|---|
| **0 tier calibration** | Judge stake, reversibility, ruin exposure, main objective; pick one of V1–V9 | Tier. Calibration has no time limit (only V4 may stop the bleeding first) |
| **01 framing** | Seven-field problem card: situation / goal gap / problem type / constraints / reversibility and cost / deliverable / acceptance and information gaps | Problem card |
| **01.5 mandate check** | F01–F12: who it is for, anti-goals, priority order, hard boundaries, output contract, decision reference | Locks F07 / F03 / F04 |
| **02 choose flow** | Three interface objects: main objective / time box / tool budget; step interface table | Flow card |
| **03 arm tools** | Scan the full candidate pool → lock the primary use column → take 1 primary + 1 backup + 1 verifier across rows → three-slot arming card → interface and budget check | Tool table (≤ 3 tools per step, 04B only) |
| **04A diverge** | Build the option pool and evaluation criteria; no cap on tool count, no scoring | Option pool |
| **Convergence gate C** | Decide whether divergence is enough; otherwise keep diverging | Gate only opens into 04B |
| **04B converge** | Work through the tool table row by row; every step must yield an intermediate artifact | Intermediate artifacts |
| **05 error gate** | Three-way triage: true error → minimal redo; unfinished → backfill; acceptable → release with annotation | Release annotation |
| **06 output** | L1 conclusion / L2 evidence / L3 trace, path replay, four acceptance ticks | Three-layer output |

**Three hard rules**: the tool budget constrains 04B only (1 primary + 1 backup + 1 verifier, at most 3 tools); conflict arbitration order is "hard floor > main objective > speed"; ruin risk has a veto (it halts the betting move only, it does not void analysis already done).

## Nine tiers V1–V9

| Tier | Name | Main objective | When to use |
|---|---|---|---|
| V1 | Light quick check | Speed and low cost | Everyday reversible small decisions, 3–10 minutes |
| V2 | Full version · six-stage loop | Correctness and deliverability | Projects / proposals / studies with a deliverable (default tier) |
| V3 | Performance version · full red team | Robustness and downside protection | Irreversible, large-stake, possibly ruinous |
| V4 | Emergency stop-the-bleed | Survival and speed of loss control | A crisis is happening; reversible first aid first |
| V5 | Exploration · double-diamond funnel | Learning speed and optionality | Direction unclear, something new is needed |
| V6 | Consensus and coordination | Agreement and executability | Multiple parties, disagreement, needs to land |
| V7 | Compliance and audit | Explainable, traceable, provable | Heavily regulated, answerable to others |
| V8 | Standard operating procedure | Throughput, cost and consistency | High-frequency repetition, needs consistency |
| V9 | Review and calibration | Learning and calibration | Post-mortems, recalibrating judgement |

## The 1547-tool matrix

**Rows are the abstraction-and-cost scale; columns are the function; domain is only a provenance index.**

| Layer | Name | Question it answers | Entries |
|---|---|---|---|
| L1 | Meta layer · paradigms | Why believe it | 123 |
| L2 | Judgement layer · mental models | How to think | 323 |
| L3 | Structure layer · frameworks | How to lay it out | 320 |
| L4 | Process layer · methods | In what order | 316 |
| L5 | Formula layer · models | What can be computed | 311 |
| L6 | Action layer · checklists and moves | What to do now | 154 |

- Six use columns across: `explain / decompose / generate / choose / prevent-error / warn`; one tool can hold several columns; **264 entries** also hang on another layer (`x`).
- **1547 entries** = 1326 general tools / models + 221 role-experience entries.
- **244 anatomy cards** (12 role thinking-and-architecture cards + 4 general backbone cards) with 23 fields each: premises, boundaries, failure conditions, semantics / corollaries / implicit assumptions / value implications, cost, verification criteria — zero discrepancy with the matrix on layer / use columns / domain / cross-layer.
- Card kinds use exactly **8 canonical values**: conceptual metaphor / mental model / analytical framework / methodology / decision framework / checklist / formal model / meta-layer paradigm (umbrella term).

## Arming tools: 1 primary, 1 backup, 1 verifier

- **Scan fully**: sweep the whole candidate pool along the use column + layers (no cap, no pruning) — the sweep is for choosing, not for using everything.
- **Arm (04B only)**: **primary** (carries this step's output) / **backup** (substitutes when the primary's premise breaks or resources fall short; never the same paradigm) / **verifier** (non-homologous check; must not share data, bias or incentive chain with the primary). **A backup is not a verifier** — the three come from different sources.
- **Fill only three slots on site**: premise and trigger / how to use it / verification criteria; if interfaces don't connect, add a bridge tool — **never a fourth tool**.
- Anti-patterns: retrofitting a use for an already-chosen tool / rummaging tool by domain / same-source primary-backup-verifier / squeezing the 3-tool budget into 04A / taking without verifying / switching the primary repeatedly without a written reason.

## Role experience map

**57 roles · 7 families · 221 role-experience entries**, all entering the matrix under the usual tool fields (name / layer / use columns / domain / one-line summary) with a `岗位·` domain prefix; the role-map page adds a second view.

| Family | Entries | Representative roles |
|---|---|---|
| Growth operations | 54 | Paid-media optimizer, e-commerce ops, live-commerce host, content ops, private-domain ops, community ops, event ops, channel distribution, brand marketing |
| Sales and service | 31 | Key-account sales, telesales / online sales, store advisor, store manager, customer success (CSM), support lead, wealth advisor, real-estate broker, auto 4S advisor |
| Product and R&D | 27 | Consumer / B2B PM, user research, interaction / visual design, data analyst, project manager, engineer, QA / DevOps / security |
| Delivery and manufacturing | 24 | Supply-chain planning, procurement, warehousing and logistics, production management, quality management, equipment / EHS, engineering projects |
| Functions and risk control | 33 | Accounting, FP&A, treasury / tax, audit and internal control, legal, HRBP / recruiting, L&D / OD, comp & benefits / admin |
| Research and decisions | 23 | Industry analyst, consultant, strategy, PE / VC investment, credit risk, insurance underwriting and claims, pricing / revenue management, trading / quant |
| Industry specialists | 29 | Restaurant chains, retail, hotels and travel, healthcare, education, legal / real estate / auto, gaming, agriculture / energy / public sector |

> Core lens: **many roles practise the same craft — one leaning toward conversion, one toward retention, one toward efficiency, one toward risk control.**  
> E.g. an ops conversion funnel = a sales pipeline = a recruiting funnel; private-domain lifecycle marketing = customer-success renewals = a store's repurchase recall.
> These role entries are about ways of thinking and structuring work (where a role sits in the chain, the key variables, the order of trade-offs), not role-specific scripts; 12 of them are now 23-field anatomy cards (漏斗诊断 / 生命周期营销 / 用户分层运营 / 留存曲线 / 保本 ROI / SPIN 销售法 / 客户健康分 / 需求优先级排序 / S&OP 产销协同 / 尽职调查 / 动态定价 / 单店模型 UE), joined by 4 general backbone cards (转化漏斗 / 用户生命周期 / RFM 模型 / NPS 净推荐值).

## AI skill

The `l1mind` skill = `SKILL.md` (operating rules and usage) + `scripts/lookup.py` (zero-dependency, read-only lookup) + `assets/` (snapshot of the control center; fallback data source).

```bash
python scripts/lookup.py stats                                  # 1547 / 264 / 132 / 244 + 6×6 + kind distribution
python scripts/lookup.py search 漏斗 --d 岗位 --limit 20         # search matrix + cards (★ = has an anatomy card)
python scripts/lookup.py pool --f 2 --l 4                        # cross-row candidate pool after locking the use column
python scripts/lookup.py card "MVP 最小化可执行"                  # full 23-field card; without a card: matrix entry + six-step check prompt
python scripts/lookup.py versions                                # the nine tiers' default settings
python scripts/lookup.py sync                                    # refresh the assets snapshot after editing the master
```

- Data source priority: `--html path` → `SZXT_HTML` env var → `assets/` snapshot (bundled, works on any machine).
- Filters: `--l layer`, `--f use column`, `--d domain` (e.g. `--d 岗位` lists all role entries), `--limit`.

## The 14-page control center

| # | Page | Purpose |
|---|---|---|
| ⓪ | One-page full chain | 10-step chain + nine tiers + hard rules + 6×6 grid + jump links (default landing) |
| ① | Tier 0 · nine-tier manual | Fit, time, main objective, exit and pitfalls for V1–V9 |
| ② | Framing · flow selection — two front gates | 01 seven-field framing → 01.5 → 02 flow selection |
| ③ | 01.5 mandate sheet | F01–F12 boundaries, goals, output alignment |
| ④ | Arming tools — on-site arming card | Lock use column → 1 primary, 1 backup, 1 verifier → three slots → interface and budget check |
| ⑤ | Thinking-tool matrix | 1547 entries, 6 layers × 6 uses, search, filter, cross-row jumps |
| ⑥ | Anatomy card library | 244 cards × 23 fields |
| ⑦ | Anatomy · standard moves and template | The 23-field intake QA form |
| ⑧ | Execution optimization · conflict and complement map | Which tool wins a conflict, how tools complement |
| ⑨ | Execution · error gate and anti-truncation | 04A → gate C → 04B → 05 three states |
| ⑩ | Output · path replay and adaptive structure | L1 / L2 / L3 output + four acceptance ticks |
| ⑪ | Rule configuration center | Edit rules, export/import, effective locally |
| ⑫ | Role experience map | 57 roles × 7 families: chain position, conversion / retention / efficiency / risk lean, same-origin roles |
| ⑬ | System manual | Intro · principles · features · flow · structure · usage · boundaries · version history · pitfalls · node trade-offs |

![Overview page preview](docs/preview-overview.png)

> L1mind is a single-file, offline thinking-and-execution system: **a tool inventory × a complementary-checks arming mechanism × a gated execution flow × role experience × a system manual** in one HTML file, plus a read-only AI skill.

## Version history

- **v1.0.0** (2026-12-29) Official release: 1547 matrix entries (1326 general tools / models + 221 role-experience entries), 244 anatomy cards (incl. 12 role thinking-and-architecture cards + 4 general backbone cards); 14-page control center (⓪–⑬); a single `l1mind` skill (`skill/` with `SKILL.md`, `scripts/lookup.py` and the `assets/` snapshot); multilingual README (Chinese master + EN / JA / KO / ES); dual license: code MIT + content CC BY-NC-SA 4.0.

## Keywords

mental models · thinking models · thinking toolkit · decision-making framework · decision journal · cognitive bias checklist · problem-solving framework · second brain · personal knowledge base · AI agent skill · WorkBuddy skill · Claude Code skill · single-file HTML · offline · no dependencies · Chinese · Munger 100 mental models · role thinking frameworks · operations funnel · retention curve · anatomy cards · pre-mortem · 1 primary 1 backup 1 verifier

中文：思维模型 · 思考工具 · 决策框架 · 决策流程 · 认知偏差 · 查理芒格 100 个思维模型 · 多元思维模型 · 问题分析 · 复盘 · 防错 · 校验清单 · 岗位经验 · 转化漏斗 · 用户生命周期 · 留存曲线 · 单文件 · 离线网页 · 不联网 · 知识库 · 第二大脑 · AI Skill · WorkBuddy Skill · Claude Code Skill · Agent Skill

## Repository layout

```
L1mind/
├─ index.html                              ← control center (14 pages embedded, GitHub Pages home, 1.4 MB single file)
├─ skill/
│  ├─ SKILL.md                             ← how to operate (rules + usage + commands)
│  ├─ scripts/lookup.py                    ← zero-dependency read-only lookup (stats/search/pool/card/versions/sync)
│  └─ assets/思考执行体系·单文件总控.html      ← snapshot of the control center (same origin as index.html)
├─ dist/
│  └─ l1mind-skill-v1.0.0.zip              ← skill package (unzips to l1mind/ folder), published on Releases
├─ docs/
│  ├─ preview-*.png                        ← page previews
│  └─ social-preview-1280x640.png          ← social preview
├─ LICENSE                                 ← code: MIT
├─ LICENSE-CONTENT                         ← content: CC BY-NC-SA 4.0
├─ README.md                               ← Chinese master
├─ README.en.md · README.ja.md · README.ko.md · README.es.md
└─ 思考执行体系·单文件总控.html              ← identical copy of the control center (same MD5 as index.html)
```


## License

| Part | Covered | License |
|---|---|---|
| **Code** | `skill/scripts/lookup.py`, scripts and styles in `index.html` | [MIT](LICENSE) |
| **Content** | the 1547-entry matrix data, 244 anatomy cards, 57-role experience, system manual, page copy, `skill/SKILL.md`, preview images under `docs/` | [CC BY-NC-SA 4.0](LICENSE-CONTENT) |

- **Free (non-commercial)**: personal study, research, non-commercial sharing and modification — attribution, indicate changes, share derivatives under the same license.
- **Commercial license required**: corporate training, paid courses / communities, client services, SaaS or commercial product integration — open an [issue](https://github.com/gooooddayy/L1mind/issues) or reach [@gooooddayy](https://github.com/gooooddayy). The CC license is non-exclusive; the copyright holder may license separately.
- **Attribution format**: `L1mind · L1 思考执行体系 — https://github.com/gooooddayy/L1mind (CC BY-NC-SA 4.0)`
- This is a personal methodology document and toolset; it is not investment, legal, medical or psychological advice — consult the relevant professional for important decisions.
- The single-file web app runs purely locally, needs no network and uploads nothing; rules live only in your own browser.

---

## English

**L1mind — an offline, single-file "Thinking-Execution System" + an AI agent skill that turns "thinking it through" into a 10-step, gate-checked process.**

It ships in two forms:

- **`index.html`** — a 14-page, zero-dependency, single-file web app (~1.4 MB, opens straight in a browser, no network needed; rules are stored in your own browser).
- **`l1mind` skill** — a folder with `SKILL.md`, a zero-dependency lookup CLI (`scripts/lookup.py`) and a snapshot of the web app. Unzip [`dist/l1mind-skill-v1.0.0.zip`](dist/l1mind-skill-v1.0.0.zip) into your agent's skills directory (e.g. `~/.workbuddy/skills/l1mind/`) and restart.

**The 10-step process**

`0 tier → 01 define → 01.5 mandate → 02 choose flow → 03 arm tools (1 primary + 1 backup + 1 independent verifier) → 04A diverge → Gate C → 04B converge → 05 error gate → 06 three-layer output`

**What's inside**

- **1547 entries in a 6-layer × 6-use matrix** (explain · decompose · generate · choose · prevent-error · warn): 1326 general tools / models (incl. 35 Munger-100 models added to complete the set) + **221 role playbooks across 57 roles in 7 families**.
- **244 anatomy cards** (incl. 12 role thinking-and-architecture cards + 4 general backbone cards) with 23 fields each: premises, boundaries, failure conditions, costs, verification criteria.
- **9 decision tiers (V1–V9)** and **1 primary + 1 backup + 1 independent verifier** — three different sources, so a backup can't double as the verifier (guards against tool misuse, single-tool bias and self-confirmation).
- **Gates that stop sloppy shortcuts**: a convergence gate that blocks premature convergence, a tri-state error gate, and a mandatory "stop-proof sentence" if you stop early: *"doing X next would not change Y, because Z"*.
- **57-role experience map** (7 families): different roles share the same craft — some lean toward conversion, some toward retention, some toward efficiency, some toward risk control.
- **Zero-dependency lookup CLI** for agents: `stats / search / pool / card / versions / sync`.


**License**: code [MIT](LICENSE) · content [CC BY-NC-SA 4.0](LICENSE-CONTENT). Personal / non-commercial use is free with attribution; commercial use (corporate training, paid courses, client work, SaaS or product integration) needs a separate commercial license — open an issue.

**Keywords**: mental models, thinking models, decision-making framework, cognitive bias checklist, second brain, AI agent skill, WorkBuddy skill, Claude Code skill, single-file HTML, offline, Chinese, Munger 100 mental models, role playbooks, decision journal, problem-solving framework.
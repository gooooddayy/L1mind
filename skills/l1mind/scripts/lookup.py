#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""思考执行体系 · 单文件总控.html 只读查询工具（零依赖）。

数据源（按优先级）：
  1. --html 参数 / 环境变量 SZXT_HTML
  2. 本技能自带的 assets/ 快照（与仓库根 index.html 同源，随包分发）

命令：
  route "一句话问题"                            一句话路由：判是否该走链路 + 建议档位 + 候选与 1 主 1 备 1 验
  stats                                        总览统计
  search 关键词... [--l N] [--f K] [--d 域]     检索矩阵 + 卡库
  pool --f K [--l N] [--limit N]               锁定主用途列后的跨行候选池（03 STEP 1）
  card 名称或关键词                             解剖卡 23 格全文；无卡则输出矩阵条目
  versions                                     九档默认配置（V1–V9）
  sync                                         把主文件同步到 assets 快照
"""
import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

SKILL_DIR = Path(__file__).resolve().parent.parent
ASSET_HTML = SKILL_DIR / "assets" / "思考执行体系·单文件总控.html"

LAYERS = {
    1: "元层 · 范式（凭什么相信）",
    2: "判断层 · 心智模型（怎么想）",
    3: "结构层 · 框架（怎么摆开）",
    4: "流程层 · 方法（按什么顺序做）",
    5: "算式层 · 模型（怎么算得出数）",
    6: "操作层 · 清单与动作（现在做什么）",
}
FUNCS = ["解释", "拆解", "生成", "选择", "防错", "警示"]
LABELS = [
    "解决什么问题", "不解决什么问题", "前提条件", "触发条件", "资源条件",
    "边界条件", "失效条件", "输入", "核心结构 / 步骤 / 变量", "输出",
    "语义含义", "推论含义", "隐含假设", "价值含义", "使用成本",
    "可组合性", "优势", "局限 / 常见误用", "检验标准",
]


def pick_html(arg=None):
    for cand in (arg, os.environ.get("SZXT_HTML"), str(ASSET_HTML)):
        if cand and Path(cand).is_file():
            return Path(cand)
    sys.exit("找不到总控 HTML：用 --html 指定路径，或设置环境变量 SZXT_HTML，或先运行 sync。")


def load(path):
    text = path.read_text(encoding="utf-8")
    i1 = text.find("const DATA = [")
    if i1 < 0:
        sys.exit("文件里找不到矩阵 DATA（const DATA = [）")
    a = i1 + len("const DATA = ")
    b = text.find("];", a) + 1
    matrix = json.loads(text[a:b])
    i2 = text.find("const DATA = [", a)
    if i2 < 0:
        sys.exit("文件里找不到卡库 DATA")
    a2 = i2 + len("const DATA = ")
    b2 = text.find("];", a2) + 1
    card_list = json.loads(text[a2:b2])
    cards = {c["n"]: c for c in card_list}
    return text, matrix, cards


def layer_of(c):
    x = c.get("x") or []
    return "主 L%d" % c["l"] + (" · 兼 " + "/".join("L%d" % k for k in x) if x else "")


def funcs_of(m):
    return "/".join(FUNCS[k] for k in m.get("f", []) if 0 <= k < len(FUNCS))


def card_fields(c):
    parts = c["v"].split("\u0001")[1:]
    out = {}
    for i, lab in enumerate(LABELS):
        seg = parts[i] if i < len(parts) else ""
        pre = lab + ":"
        out[lab] = seg[len(pre):] if seg.startswith(pre) else seg
    return out


def cmd_stats(text, matrix, cards):
    xcnt = sum(1 for m in matrix if m.get("x"))
    domains = sorted({m["d"].split("·")[0] for m in matrix})
    print("矩阵条目：%d ｜ 带 x 跨层：%d ｜ 主领域：%d ｜ 解剖卡：%d" % (len(matrix), xcnt, len(domains), len(cards)))
    print("\n各层（主层）条目数 / 其中有卡：")
    for l in range(1, 7):
        n = sum(1 for m in matrix if m["l"] == l)
        c = sum(1 for m in matrix if m["l"] == l and m["n"] in cards)
        print("  L%d %-22s %4d / %3d" % (l, LAYERS[l], n, c))
    print("\n各用途列（含兼挂）条目数：")
    for k, fn in enumerate(FUNCS):
        n = sum(1 for m in matrix if k in m["f"])
        c = sum(1 for n_ in cards.values() if k in n_["f"])
        print("  %d %s  %4d（有卡 %d）" % (k, fn, n, c))
    print("\n6 层 × 6 用 分布（条目 / 有卡）：")
    for l in range(1, 7):
        row = []
        for k in range(6):
            n = sum(1 for m in matrix if m["l"] == l and k in m["f"])
            c = sum(1 for m in cards.values() if m["l"] == l and k in m["f"])
            row.append("%d/%d" % (n, c))
        print("  L%d  " % l + "  ".join("%9s" % x for x in row))
    kinds = {}
    for c in cards.values():
        kinds[c["kind"]] = kinds.get(c["kind"], 0) + 1
    print("\n卡库 kind 分布：")
    for k, v in sorted(kinds.items(), key=lambda kv: -kv[1]):
        print("  %-22s %d" % (k, v))


def cmd_search(matrix, cards, args):
    q = " ".join(args.q).strip().lower()
    tokens = [t for t in q.split() if t]
    hits = []
    for m in matrix:
        if args.l is not None and m["l"] != args.l:
            continue
        if args.f is not None and args.f not in m["f"]:
            continue
        if args.d and not m["d"].startswith(args.d):
            continue
        c = cards.get(m["n"])
        name = m["n"].lower()
        s = m.get("s", "").lower()
        d = m["d"].lower()
        cdef = (c["def"].lower() if c else "")
        cv = (c["v"].lower().replace("\u0001", " ") if c else "")
        hay = " ".join([name, s, d, cdef, cv])
        if tokens and not all(t in hay for t in tokens):
            continue
        score = 0
        if name == q:
            score = 100
        elif q and q in name:
            score = 60
        elif q and q in cdef:
            score = 45
        elif q and (q in s or q in d):
            score = 30
        elif q and q in cv:
            score = 10
        hits.append((score, m["l"], m["n"], m, c))
    hits.sort(key=lambda t: (-t[0], t[1], t[2]))
    total = len(hits)
    lim = args.limit if args.limit and args.limit > 0 else total
    print("命中 %d 条（显示前 %d 条）" % (total, min(lim, total)))
    for score, l, _, m, c in hits[:lim]:
        tag = "★" if c else "·"
        x = ("｜兼 L" + "/L".join(str(k) for k in m["x"])) if m.get("x") else ""
        print("%s [L%d｜%s｜%s%s] %s" % (tag, m["l"], funcs_of(m), m["d"], x, m["n"]))
        print("    %s" % m.get("s", ""))
        if c and score >= 45:
            print("    卡：%s" % c["def"])


def cmd_pool(matrix, cards, args):
    if args.f is None:
        sys.exit("pool 必须带 --f K（0 解释 / 1 拆解 / 2 生成 / 3 选择 / 4 防错 / 5 警示）")
    if not 0 <= args.f <= 5:
        sys.exit("--f 只能是 0–5")
    rows = [m for m in matrix if args.f in m["f"] and (args.l is None or m["l"] == args.l)]
    print("锁定主用途列【%s】%s：跨行候选 %d 条（★=有解剖卡）" % (
        FUNCS[args.f], ("· 仅 L%d" % args.l) if args.l else "· 全部 6 层", len(rows)))
    lim = args.limit if args.limit and args.limit > 0 else len(rows)
    shown = 0
    for l in range(1, 7):
        if args.l is not None and l != args.l:
            continue
        sub = [m for m in rows if m["l"] == l]
        if not sub:
            continue
        print("\nL%d %s（%d）" % (l, LAYERS[l], len(sub)))
        for m in sub:
            if shown >= lim:
                print("  …（已截断，--limit 0 看全部）")
                return
            tag = "★" if m["n"] in cards else " "
            x = (" 兼 L" + "/L".join(str(k) for k in m["x"])) if m.get("x") else ""
            print("  %s %s｜%s%s｜%s" % (tag, m["n"], m["d"], x, m.get("s", "")))
            shown += 1


def cmd_card(matrix, cards, args):
    q = " ".join(args.name).strip()
    mm = {m["n"]: m for m in matrix}
    if q in mm:
        m = mm[q]
        c = cards.get(q)
        print("# %s" % q)
        print("- 矩阵：L%d %s ｜ 用途列：%s ｜ 领域：%s ｜ 跨层：%s ｜ 有解剖卡：%s" % (
            m["l"], LAYERS[m["l"]], funcs_of(m), m["d"],
            ("、".join("L%d" % k for k in m["x"]) if m.get("x") else "无"),
            "是" if c else "否"))
        print("- 摘要：%s" % m.get("s", ""))
        if not c:
            print("\n（该条在矩阵里没有解剖卡；按卡库页的「六步过检」通用顺序现场过检即可。）")
            return
        print("- 一句话定义：%s" % c["def"])
        print("- 类型：%s" % c["kindFull"])
        print("- 层级锚点：%s" % layer_of(c))
        print("- 用途列：%s" % "、".join(FUNCS[k] for k in c["f"]))
        f = card_fields(c)
        for lab in LABELS:
            print("- %s：%s" % (lab, f.get(lab, "")))
        return
    ql = q.lower()
    hits = [m for m in matrix if ql in m["n"].lower()]
    if not hits:
        hits = [m for m in matrix if ql in (m.get("s", "") + m["d"]).lower()]
    if not hits:
        print("矩阵里没有匹配「%s」的条目。" % q)
        return
    print("没有同名条目；相近候选 %d 条（用完整名再查）：" % len(hits))
    for m in hits[:20]:
        print("  %s%s" % ("★ " if m["n"] in cards else "  ", m["n"]))


# ---------------- route：一句话路由（关键词规则，非语义理解） ----------------

# 档位关键词：按优先级从高到低，先命中先定档（V2 为默认，不在此表）
TIER_RULES = [
    ("V4", ["止损", "危机", "爆雷", "暴雷", "出事", "崩了", "宕机", "舆情", "被投诉", "紧急", "告急",
            "现金流断", "撑不住", "先止血", "正在恶化", "连夜", "马上要", "outage", "incident", "crisis", "emergency"]),
    ("V9", ["复盘", "校准", "事后", "回顾", "总结一下", "哪里错了", "教训", "下次怎么避免", "吸取",
            "retro", "post-mortem", "postmortem", "look back"]),
    ("V7", ["合规", "审计", "监管", "法务", "仲裁", "诉讼", "被查", "举证", "留痕", "备案", "追责", "合规审查",
            "compliance", "audit", "regulat"]),
    ("V6", ["共识", "分歧", "对齐", "多方", "开会", "协同", "说服", "拉齐", "会议", "意见不一", "各部门", "跨部门",
            "consensus", "align", "stakeholder", "disagree"]),
    ("V5", ["探索", "新方向", "创新", "不知道做什么", "从0到1", "新业务", "头脑风暴", "没想好", "方向不明", "试错",
            "explore", "brainstorm", "new direction", "ideat"]),
    ("V8", ["sop", "标准作业", "高频", "重复", "批量处理", "每天都要", "例行", "作业指导",
            "runbook", "routine", "checklist for every"]),
    ("V3", ["不可逆", "大额", "归零", "全押", "押上", "身家", "生死", "被收购", "重仓", "赌上", "定生死", "押注",
            "裁员", "irreversible", "all-in", "bet the company", "existential"]),
    ("V1", ["随便", "小事", "吃什么", "买哪个", "选哪个", "哪个好", "快速", "一眼", "几个选项", "三选一", "二选一",
            "quick", "small decision", "which one"]),
]
DECISION_MARKERS = ["该不该", "要不要", "值不值", "选哪", "怎么选", "如何选", "怎么办", "为什么", "如何",
                    "怎么", "能否", "是否", "能不能", "值得", "决定", "决策", "方案", "计划", "对比",
                    "评估", "判断", "取舍", "风险", "先做", "优先", "继续", "停", "换", "选",
                    "should i", "should we", "whether", "which", "worth", "decide", "decision", "choose",
                    "vs", "why ", "how ", "risk"]
# 明显不属于 L1 链路的请求信号（没有决策/问题信号时才判 NONE）
OUT_PATTERNS = ["翻译", "润色", "改写", "写代码", "帮我写", "实现一个", "修 bug", "报错", "查资料", "查一下",
                "搜索", "天气", "讲个笑话", "写首诗", "写一首", "总结这篇文章", "解释一下这个函数",
                "这段代码", "正则", "写个脚本", "写个", "写一个", "写一段", "脚本", "代码", "函数",
                "python", "excel", "sql", "html", "css", "前端", "网页", "起个名", "取个名",
                "translate", "polish this", "rewrite", "write code", "fix bug", "weather", "tell me a joke",
                "write a poem", "summarize this article"]
EN_STOP = {"the", "and", "for", "with", "this", "that", "from", "into", "about", "what", "when", "why",
           "how", "does", "did", "can", "could", "will", "would", "your", "our", "are", "was", "were",
           "have", "has", "had", "not", "but", "you", "they", "them", "its", "should", "whether", "which"}
# 对话填充词：不作为检索特征
STOP_GRAMS = {"怎么", "什么", "一下", "帮我", "该不", "不该", "要不", "不要", "这个", "那个", "可以", "我们",
              "你们", "他们", "我想", "请问", "如何", "应该", "是不", "不是", "到底", "有没", "没有", "一个",
              "现在", "就是", "还是", "或者", "因为", "所以", "如果", "但是", "然后", "分析", "看看",
              "看下", "问题", "情况", "的话", "到底", "么办", "么选", "么做", "怎样", "值得", "值不",
              "不值", "工作", "公司", "团队", "业务", "用户", "时间", "数据", "方案", "产品", "项目",
              "觉得", "感觉", "想要", "希望", "需要", "目前", "现在", "有没", "不能", "能不", "不会",
              "哪个", "哪些", "我该", "该选", "选哪", "这次", "下次", "这种", "那种", "为什", "总是",
              "老是", "一直", "其实", "不过", "真的", "看看"}

# 口语同义扩展：把常见问法映射到矩阵里实际存在的工具用词（只做检索扩词，不做语义判断）
EXPAND = [
    (("换工作", "跳槽", "辞职", "离职", "职业选择", "择业"), ("机会成本", "遗憾", "决策矩阵")),
    (("涨", "降价", "提价", "提价", "定价", "价格", "多少钱"), ("定价", "价格弹性")),
    (("广告", "投放", "投流", "ROI", "获客", "拉新"), ("投放", "获客", "转化")),
    (("库存", "备货", "缺货", "压货"), ("库存", "供应链")),
    (("融资", "估值", "投资", "股权", "合伙", "分股"), ("融资", "估值", "股权", "激励")),
    (("招聘", "面试", "招人", "用人"), ("招聘", "面试", "人才")),
    (("管理", "下属", "带团队", "领导", "授权"), ("管理", "授权", "激励")),
    (("开会", "会议", "对齐"), ("会议", "共识")),
    (("学习", "读书", "阅读"), ("学习", "阅读")),
    (("拖延", "忙", "效率", "时间管理"), ("时间管理", "拖延", "精力")),
    (("说服", "谈判", "汇报", "沟通"), ("谈判", "说服", "表达")),
    (("投诉", "客服", "售后", "差评"), ("投诉", "服务补救")),
    (("预算", "花钱", "成本", "省钱"), ("成本", "预算")),
    (("竞争", "护城河", "战略", "对手"), ("竞争", "战略", "护城河")),
    (("需求", "优先级", "排期", "产品"), ("优先级", "需求", "产品")),
    (("增长", "裂变", "私域", "转化", "成交"), ("增长", "裂变", "转化")),
    (("纠结", "两难", "选择", "二选一", "三选一"), ("决策矩阵", "机会成本", "期望值")),
    (("执行不下去", "落不了地", "推不动"), ("执行", "落地", "阻力")),
    (("风险", "仓位", "止损", "亏"), ("风险", "止损", "仓位")),
    (("复盘", "回顾", "教训", "总结一下", "哪里错了"), ("复盘", "事后", "AAR", "教训")),
    (("宕机", "崩溃", "故障", "挂了", "事故"), ("故障", "恢复", "灾备")),
    (("危机", "止损", "爆雷", "暴雷", "舆情", "现金流断"), ("危机", "止损", "风险")),
    (("合规", "监管", "审计", "被查", "法务", "诉讼", "追责"), ("合规", "审计", "内控")),
    (("共识", "分歧", "对齐", "意见不一", "会议"), ("共识", "会议", "分歧")),
    (("探索", "新方向", "创新", "从0到1", "新业务", "头脑风暴"), ("探索", "双钻", "创新")),
    (("流失", "召回", "沉睡", "不活跃"), ("流失", "召回", "预警")),
    (("留存", "复购", "续费", "续约", "粘性", "留存率"), ("留存", "流失", "复购")),
    (("sop", "标准作业", "高频", "重复", "例行", "runbook"), ("sop", "标准作业", "流程")),
    (("不可逆", "大额", "归零", "全押", "押上", "身家", "重仓", "赌上", "押注", "裁员", "生死"),
     ("止损", "安全边际", "风险", "仓位")),
]

# 英文问法 → 矩阵里的中文用词（跨语言检索桥：整词匹配，只做检索扩词，不做语义判断）
EN2ZH = [
    (("opportunity cost",), ("机会成本",)),
    (("sunk cost",), ("沉没成本",)),
    (("quit", "resign", "resigning", "job change", "change job", "change jobs", "career change",
      "leave my job", "quit my job", "career"), ("换工作", "辞职")),
    (("hire", "hiring", "recruit", "recruiting", "recruitment", "interview", "interviews", "headcount"),
     ("招聘", "面试", "人才")),
    (("layoff", "layoffs", "lay off", "downsize", "downsizing"), ("裁员", "成本")),
    (("price", "prices", "pricing", "price increase", "raise price", "raise prices", "price hike"),
     ("定价", "价格弹性")),
    (("roadmap", "prioritize", "prioritization", "priorities", "priority", "backlog"), ("优先级", "需求")),
    (("retention", "churn", "attrition", "stickiness"), ("留存", "流失")),
    (("funnel", "conversion", "convert", "conversion rate"), ("漏斗", "转化")),
    (("growth", "acquisition", "user growth"), ("增长", "获客", "拉新")),
    (("marketing", "ad", "ads", "advertising", "campaign", "campaigns"), ("营销", "投放")),
    (("budget", "budgets", "budgeting"), ("预算", "成本")),
    (("fundraising", "funding", "raise capital", "raise money", "valuation", "investor", "investors", "vc"),
     ("融资", "估值")),
    (("startup", "startups", "start a company", "start a startup", "found a company", "entrepreneur", "founder"),
     ("创业",)),
    (("invest", "investing", "investment", "portfolio"), ("投资",)),
    (("risk", "risks", "downside", "tradeoff", "trade-off", "tradeoffs"), ("风险", "取舍")),
    (("competitor", "competitors", "competition", "competitive", "moat"), ("竞争", "护城河")),
    (("strategy", "strategic"), ("战略",)),
    (("innovation", "innovate", "new product", "new business"), ("创新", "探索")),
    (("brainstorm", "brainstorming", "ideation", "explore", "exploration"), ("探索", "头脑风暴")),
    (("negotiate", "negotiation", "negotiating"), ("谈判",)),
    (("persuade", "persuasion", "persuading", "pitch"), ("说服",)),
    (("meeting", "meetings", "consensus", "align", "alignment", "disagree", "disagreement",
      "stakeholder", "stakeholders"), ("会议", "共识")),
    (("delegate", "delegation", "delegating", "manage a team", "people management", "motivate", "motivation"),
     ("管理", "激励", "授权")),
    (("compliance", "audit", "regulation", "regulator", "regulatory", "lawsuit", "litigation"), ("合规", "审计")),
    (("postmortem", "post-mortem", "retrospective", "retro", "lessons learned", "what went wrong"), ("复盘",)),
    (("sop", "runbook", "standard operating procedure", "workflow"), ("sop", "流程")),
    (("supply chain", "inventory", "stockout", "stockouts"), ("供应链", "库存")),
    (("customer", "customers", "customer success", "account"), ("客户",)),
    (("satisfaction", "nps", "loyalty", "loyal"), ("满意", "nps")),
    (("time management", "procrastination", "procrastinate", "productivity", "overwhelmed"), ("时间管理", "精力")),
    (("conflict", "conflicts", "tension", "argument"), ("冲突", "沟通")),
    (("experiment", "experiments", "a/b test", "ab test", "hypothesis", "validate", "validation"),
     ("实验", "假设", "验证")),
    (("cash flow", "runway", "burn rate", "cash"), ("现金流",)),
    (("scale", "scaling", "expand"), ("规模", "增长")),
    (("subscription", "subscriptions", "renewal", "upsell"), ("订阅", "留存")),
    (("okr", "okrs", "goal", "goals", "objective", "objectives"), ("okr", "目标")),
    (("kpi", "kpis", "metric", "metrics"), ("指标", "kpi")),
    (("feasibility", "feasible", "build or buy"), ("可行性", "自建", "采购")),
    (("one-on-one", "1:1"), ("反馈",)),
    (("product", "products", "feature", "features"), ("产品", "功能")),
    (("plan", "planning"), ("计划",)),
]


def _bigrams(s):
    """英文/数字取整词，中文切 2-gram（去填充词）。"""
    s = s.lower()
    grams = set()
    for w in re.findall(r"[a-z0-9]+", s):
        if len(w) >= 3 and w not in EN_STOP:
            grams.add(w)
    for run in re.findall(r"[\u4e00-\u9fff]+", s):
        for i in range(len(run) - 1):
            g = run[i:i + 2]
            if g not in STOP_GRAMS:
                grams.add(g)
    return grams


def _route_score(grams, m, c):
    name = m["n"].lower()
    summ = m.get("s", "").lower()
    dom = m["d"].lower()
    cdef = c["def"].lower() if c else ""
    cv = c["v"].lower() if c else ""
    sc = 0
    for g in grams:
        if g in name:
            sc += 6
        elif g in summ:
            sc += 3
        elif g in dom:
            sc += 1
        elif c and g in cdef:
            sc += 2
        elif c and g in cv:
            sc += 1
    return sc


def _expand_terms(q):
    terms = []
    for trig, ts in EXPAND:
        if any(t in q for t in trig):
            for t in ts:
                if t not in terms:
                    terms.append(t)
    return terms


def _en_terms(ql):
    """英文问法 → 矩阵中文用词（整词 / 整短语匹配）。"""
    out = []
    for pats, terms in EN2ZH:
        if any(re.search(r"(?<![a-z])" + re.escape(p) + r"(?![a-z])", ql) for p in pats):
            for t in terms:
                if t not in out:
                    out.append(t)
    return out


def _term_score(t, m, c):
    if t in m["n"].lower():
        return 8
    if t in m.get("s", "").lower():
        return 4
    if c and t in c["def"].lower():
        return 3
    if t in m["d"].lower():
        return 1
    if c and t in c["v"].lower():
        return 1
    return 0


def parse_versions(text):
    i = text.find(" modes:[")
    if i < 0:
        return {}
    chunk = text[i:i + 6000]
    pat = re.compile(r'\{code:"(V\d+)",name:"([^"]+)",opt:"([^"]+)",div:"([^"]+)",budget:"([^"]+)",gate:"([^"]+)"\}')
    return {m.group(1): m.groups() for m in pat.finditer(chunk)}


def _tier_line(code, modes):
    t = modes.get(code)
    if not t:
        return code
    return "%s %s ｜ 主优化：%s ｜ 预算：%s ｜ 门：%s" % (code, t[1], t[2], t[4], t[5])


def cmd_route(text, matrix, cards, args):
    q = " ".join(args.q).strip()
    if len(q) < 2:
        sys.exit('用法：lookup.py route "一句话问题"')
    ql = q.lower()
    modes = parse_versions(text)

    tier = None
    for code, kws in TIER_RULES:
        hit = [k for k in kws if k in ql]
        if hit:
            tier, tier_hit = code, hit
            break
    out_hit = [p for p in OUT_PATTERNS if p in ql]
    dec_hit = [k for k in DECISION_MARKERS if k in ql]

    grams = _bigrams(q)
    zh_terms = _en_terms(ql)
    extra = _expand_terms(ql)
    for t in zh_terms + _expand_terms(" ".join(zh_terms)):
        if t not in extra:
            extra.append(t)
    scored = []
    for m in matrix:
        c = cards.get(m["n"])
        sc = _route_score(grams, m, c)
        for t in extra:
            sc += _term_score(t, m, c)
        if sc > 0:
            scored.append((sc, m, c))
    scored.sort(key=lambda t: (-t[0], t[1]["l"], t[1]["n"]))

    WEAK_DEC = {"怎么", "如何", "为什么", "怎么办"}
    print("【L1 一句话路由】%s" % q)
    if out_hit and tier is None and not [k for k in dec_hit if k not in WEAK_DEC]:
        print("判定：NONE —— 这不像需要「定档 / 配工具 / 防错」的决策或执行问题（命中非链路信号：%s）。" % "、".join(out_hit[:3]))
        print("     直接用通用能力完成即可；若背后其实有取舍、风险或先后顺序要判断，改写成「要不要…／选哪个…／怎么避免出错」再跑一次。")
        return
    if tier is None and not dec_hit and (not scored or scored[0][0] < 6):
        print("判定：NONE —— 没识别到决策 / 问题信号，也没有匹配到工具。")
        print("     把问题写成一句带取舍的话（该不该 / 要不要 / 选哪个 / 怎么避免出错 / 为什么总…）再试。")
        return

    if tier:
        print("判定：属于 L1 链路 · 建议档位 %s（命中关键词：%s）" % (tier, "、".join(tier_hit[:3])))
    else:
        print("判定：属于 L1 链路 · 建议档位 V2（未命中特殊档位关键词 → 默认主档；3–10 分钟可逆小决定可降 V1）")
        tier = "V2"
    print("档位：%s" % _tier_line(tier, modes))
    if tier == "V4":
        print("链路：V4 先可逆止血（一屏止血单，不查工具）→ 事后补 0 定档 + 复盘（V9）")
    elif tier == "V1":
        print("链路：0 定档 → 01 一问定性 → 三态快判（截停仍须写举证句）｜ 工具 2 件：1 主 + 1 防错/警示")
    else:
        print("链路：0 定档 → 01 定性 → 01.5 委托确认 → 02 选流程 → 03 配工具 → 04A 发散 → 收敛门 C → 04B 收敛执行 → 05 防错门 → 06 输出")
    if tier in ("V1", "V4"):
        print("工具预算：本档不配 1 主 1 备 1 验三件（V1 用 1 主 + 1 防错/警示；V4 单件可逆止血），以下候选仅供止血 / 快诊取用。")

    if not scored:
        print("\n候选池：矩阵里没有匹配「%s」的条目 —— 用 `search` 换关键词，或直接按 01 定性后人工选。" % q)
        return
    print("\n候选池（按关键词相关度，最多 8 条；★=有解剖卡%s）：" % ("；已扩词（口语 / 英文词桥）：" + "、".join(extra[:4]) if extra else ""))
    for i, (sc, m, c) in enumerate(scored[:8], 1):
        tag = "★" if c else "·"
        print("  %d. %s L%d｜%s｜%s  %s" % (i, tag, m["l"], funcs_of(m), m["d"], m["n"]))
        print("       %s" % m.get("s", ""))

    # 1 主 1 备 1 验：主=相关度最高；备=不同层的次高（不重复同一层）；验=防错/警示类且层不同于主、备
    top_sc, top, _ = scored[0]
    if top_sc < 6:
        print("\n候选相关度不足（最高 %d 分）—— 不建议直接落单；先 `search` 换关键词，或按 01 定性把问题写具体。" % top_sc)
        return
    used_layers = {top["l"]}
    if tier == "V1":
        print("\n快诊两件（V1 不配三件：1 主 + 1 防错/警示）：")
        print("  主：%s（L%d｜%s）" % (top["n"], top["l"], funcs_of(top)))
        guard = next((m for sc, m, c in scored[1:] if m["l"] not in used_layers and (4 in m["f"] or 5 in m["f"])), None)
        if guard:
            print("  防错/警示：%s（L%d｜%s）" % (guard["n"], guard["l"], funcs_of(guard)))
        else:
            print("  防错/警示：候选池里没有合适项 —— 用 `pool --f 4`（防错）或 `pool --f 5`（警示）补一件")
    elif tier == "V4":
        print("\nV4 先可逆止血，不在候选里落单三件；止血后按 V9 复盘，再用 1 主 1 备 1 验重做。")
    else:
        print("\n建议三件（仅 04B 落单时填；先扫全再落单）：")
        print("  主：%s（L%d｜%s）" % (top["n"], top["l"], funcs_of(top)))
        backup = next((m for sc, m, c in scored[1:] if m["n"] != top["n"] and m["l"] not in used_layers), None)
        if backup:
            used_layers.add(backup["l"])
            print("  备：%s（L%d｜%s）—— 主的前提破或资源不够时换它，不重复同一层 / 同一范式" % (backup["n"], backup["l"], funcs_of(backup)))
        else:
            print("  备：候选池里没有跨层备选 —— 用 `pool --f %d` 跨行补一个（备不能省，也不能拿验顶替）" % top["f"][0])
        verify = next((m for sc, m, c in scored
                       if m["n"] not in (top["n"], backup["n"] if backup else None)
                       and m["l"] not in used_layers and (4 in m["f"] or 5 in m["f"])), None)
        if verify:
            print("  验：%s（L%d｜%s）—— 非同源检验：不得与主共用数据、偏误或考核链" % (verify["n"], verify["l"], funcs_of(verify)))
        else:
            print("  验：候选池里没有合适的防错/警示类非同源项 —— 用 `pool --f 4`（防错）或 `pool --f 5`（警示）补检；备不是验，不能省")
    print("\n说明：route 是关键词规则（不调用模型、不联网），只负责把一句话送进正确的档位与候选池；候选与三件只是检索结果，可能不贴题，")
    print("     以 03 扫全后的落单为准。落单前按：")
    print("     `pool --f K --l N` 扫全 → 填配器三格 → 接口与预算验；看卡：`python scripts/lookup.py card \"<工具名>\"`")


def cmd_versions(text):
    for g in parse_versions(text).values():
        print("%s %s ｜ 主优化：%s ｜ 发散：%s ｜ 预算：%s ｜ 门：%s" % g[:6])


def cmd_sync(html_path):
    ASSET_HTML.parent.mkdir(parents=True, exist_ok=True)
    if html_path.resolve() == ASSET_HTML.resolve():
        sys.exit("当前用的已经是 assets 快照，无需同步。")
    shutil.copyfile(html_path, ASSET_HTML)
    print("已同步快照：%s → %s" % (html_path, ASSET_HTML))


def main():
    p = argparse.ArgumentParser(description="思考执行体系·单文件总控 查询工具")
    p.add_argument("--html", default=None, help="总控 HTML 路径（默认读本技能 assets 快照）")
    sub = p.add_subparsers(dest="cmd", required=True)

    pr = sub.add_parser("route")
    pr.add_argument("q", nargs="+")

    sub.add_parser("stats")

    ps = sub.add_parser("search")
    ps.add_argument("q", nargs="+")
    ps.add_argument("--l", type=int, default=None)
    ps.add_argument("--f", type=int, default=None)
    ps.add_argument("--d", default=None)
    ps.add_argument("--limit", type=int, default=15)

    pp = sub.add_parser("pool")
    pp.add_argument("--f", type=int, required=True)
    pp.add_argument("--l", type=int, default=None)
    pp.add_argument("--limit", type=int, default=60)

    pc = sub.add_parser("card")
    pc.add_argument("name", nargs="+")

    sub.add_parser("versions")
    sub.add_parser("sync")

    args = p.parse_args()
    path = pick_html(args.html)
    if args.cmd == "sync":
        cmd_sync(path)
        return
    text, matrix, cards = load(path)
    if args.cmd == "route":
        cmd_route(text, matrix, cards, args)
    elif args.cmd == "stats":
        cmd_stats(text, matrix, cards)
    elif args.cmd == "search":
        cmd_search(matrix, cards, args)
    elif args.cmd == "pool":
        cmd_pool(matrix, cards, args)
    elif args.cmd == "card":
        cmd_card(matrix, cards, args)
    elif args.cmd == "versions":
        cmd_versions(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_note.py — 文献阅读笔记自检（结构与质量门）

用法：
    python scripts/check_note.py notes/vaswani2017-attention.md
    python scripts/check_note.py notes/                  # 检查目录下所有笔记
    python scripts/check_note.py notes/ --abstract       # 仅摘要卡（放宽证据下限）
    python scripts/check_note.py notes/ --strict --json

检查项：
  - YAML frontmatter 必填字段与取值（含 authors / keywords）
  - 对应阅读级别（L1/L2/L3）的必填章节
  - 占位符残留（{{...}} / TODO / 待补充 等）
  - 去重后的定位符数量、第 5 节结果数值数量与基线/消融关键词
  - 4.3 分型骨架（theory：公式详解+推导主线；system：机制/形式化+判据读法+附录2）
  - 模型设定是否被整体下沉到附录 2（references/08 反向硬约束）
  - 覆盖矩阵 / 术语表 / 过渡句 / 长句 / 正文字数（按 paper_type）
  - 7.1 作者局限复述 + 7.2 进一步局限
  - L3 第 11 节复现计划中的 Python 代码、第 12 节公式核查
  - 第 0/8 节的关键内容

退出码：0 通过；1 检查未通过；2 路径或参数错误（路径不存在等）。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------- 常量

REQUIRED_FM = [
    "paper_id", "title", "authors", "year", "venue", "keywords",
    "reading_level", "status", "created", "updated",
]

SECTIONS = {
    "L1": {0: "速览", 1: "论文信息", 2: "研究背景与问题定义",
           4: "方法", 5: "实验与证据", 7: "批判性评估"},
    "L2": {0: "速览", 1: "论文信息", 2: "研究背景与问题定义", 3: "相关工作与定位",
           4: "方法", 5: "实验与证据", 6: "主要发现", 7: "批判性评估",
           8: "关键原文摘录"},
    "L3": {0: "速览", 1: "论文信息", 2: "研究背景与问题定义", 3: "相关工作与定位",
           4: "方法", 5: "实验与证据", 6: "主要发现", 7: "批判性评估",
           8: "关键原文摘录", 9: "复现计划", 10: "公式与推导核查"},
}

LOCATOR_MIN = {"L1": 3, "L2": 8, "L3": 15}
SECTION5_NUM_MIN = {"L1": 2, "L2": 4, "L3": 6}
STYLE_AI_WORDS = [
    "旨在", "致力于", "值得注意", "需要强调", "彰显", "凸显", "赋能", "助力",
    "无缝", "深度融合", "范式", "深入探讨", "系统性地", "大量实验",
    "不仅", "而是", "并非", "恰恰", "本质上", "换言之", "综上所述", "总而言之",
    "一句话直觉", "核心在于", "具体而言", "由此可见",
]
SUSPECT_GRAMMAR = [
    "挑得可靠", "选得可靠", "不精确正确", "都不精确", "大致完全",
    "落在场景", "落在情况", "幅度随系统变",
]

PACKAGING_WORDS = [
    "纪律", "法则", "口诀", "心法", "抓手", "飞轮", "三拍", "四拍",
    "三板斧", "组合拳", "原子工具", "恒等分量", "分治", "骨干模型",
    "封顶", "靠人眼", "威胁",
]

BANNED_PHRASES = [
    "该图为流程示意图", "没有坐标轴", "处理侧", "输入侧", "输出侧", "分四拍",
    "换回坐标", "白拿", "零蓝图", "都变差", "都下降",
    "读不出物理", "不懂物理", "物理上不对", "不像已知物理",
    "存不进", "取不到", "掉分", "跑不通", "拆掉",
    "接不上", "跟不上", "搞不定", "没戏", "差远了", "拿不出手",
    "打折看", "打个问号", "站不住", "不够看",
    "领域差", "分辨不了",
]

STYLE_DASH_MAX = 0
STYLE_SEMI_PER_K = 2.0
STYLE_COLON_PER_K = 4.0

PAPER_TYPES = ("theory", "system", "empirical", "dataset", "survey")
# §4 重心小节的标题关键词：按 paper_type 定位，不写死 4.3
# （empirical + theory 混合型会把重心顺延到 4.4，见 references/08 2.2）
CORE_TITLE_KEYS = {
    "theory": ("公式",),
    "system": ("机制", "形式化", "判据"),
    # 笔记正文按 references/04 少用"判据"硬译，重心标题可用"误差指标/误差传播"，
    # 旧词保留以兼容既有笔记。
    "empirical": ("测量", "判据", "误差指标", "误差传播"),
    "dataset": ("统计", "判据", "指标定义", "数据质量"),
    "survey": ("证据分级", "分类轴"),
}
# 模型设定的判别词：用于检查"模型只出现在附录 2、§4 看不到"
# 附录侧用词面判别；§4 侧必须真的展示出随机过程式（行间公式里出现 dX_t / dZ / d\varepsilon），
# 只在正文里提到"状态变量"不算——那正是模型被下沉时的典型症状。
APPENDIX_MODEL_KEYS = ("dX_t", "dZ", "d\\varepsilon", "布朗运动", "随机过程", "状态变量")
SECTION4_PROCESS_KEYS = ("dX_t", "dZ", "d\\varepsilon")
# 篇幅与原文匹配：每页对应 250–700 字正文；不设固定字数封顶
PAGES_PER_CHAR = (250, 700)
ABSTRACT_LOCATOR_MIN = 1
ABSTRACT_SECTION5_NUM_MIN = 1

PLACEHOLDER_RE = re.compile(r"\{\{[^}]*\}\}|\bTODO\b|\bTBD\b|待补充|待填写|\bXXX+\b|\?\?\?")
LOCATOR_RE = re.compile(
    r"\[[^\]\n]*(?:§\s*\d|Sec\.|Section\s*\d|Table\s*\d|Tab\.\s*\d|"
    r"Fig(?:ure)?\.?\s*\d|Eq(?:uation)?\.?\s*\(?\d|pp?\.\s*\d|arXiv[: ]|L\d)[^\]\n]*\]"
)
ABSTRACT_LOC_RE = re.compile(r"\[(?:Abstract|摘要)[^\]]*\]")
RESULT_NUM_RE = re.compile(r"\d+(?:\.\d+)?\s*%|\d+\.\d+")
HEADING_RE = re.compile(r"^##\s+(\d+)\.\s*(.+?)\s*$", re.MULTILINE)
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

SKIP_NAMES = {"index.md", "matrix.md", "readme.md", "synthesis.md"}
SKIP_PREFIXES = ("synthesis-", "note-", "speed-card-", "template-")


class Report:
    def __init__(self, path: Path):
        self.path = path
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.meta: dict[str, str] = {}
        self.stats: dict[str, int] = {}
        self.abstract = False

    def error(self, code: str, msg: str) -> None:
        self.errors.append(f"[{code}] {msg}")

    def warn(self, code: str, msg: str) -> None:
        self.warnings.append(f"[{code}] {msg}")


# ---------------------------------------------------------------- 解析

def split_frontmatter(text: str) -> tuple[dict[str, str], str]:
    text = text.lstrip("\ufeff")
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines()
    if len(lines) < 2 or lines[0].strip() != "---":
        return {}, text
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, text
    fm: dict[str, str] = {}
    for raw in lines[1:end]:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if val in ("|", ">"):  # 块标量：忽略后续缩进行
                val = ""
            fm[key] = val.strip().strip('"').strip("'")
    return fm, "\n".join(lines[end + 1:])


def split_sections(body: str) -> dict[int, str]:
    matches = list(HEADING_RE.finditer(body))
    sections: dict[int, str] = {}
    for idx, m in enumerate(matches):
        num = int(m.group(1))
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        if num not in sections:  # 保留第一次出现
            sections[num] = body[start:end]
    return sections


def count_locators(text: str, abstract: bool) -> int:
    found = set(LOCATOR_RE.findall(text))
    if abstract:
        found |= set(ABSTRACT_LOC_RE.findall(text))
    return len(found)


def estimate_body_cjk(body: str) -> int:
    """粗略估算正文汉字数：排除标题、表格、图片块、图注与图说明、行间公式、引用块、附录。"""
    total = 0
    in_math = False
    in_appendix = False
    after_caption = False
    for ln in body.splitlines():
        s = ln.strip()
        if s.startswith("## 附录"):
            in_appendix = True
        if in_appendix:
            continue
        if s.startswith("$$"):
            in_math = not in_math
            continue
        if in_math:
            continue
        if not s:
            continue
        if s.startswith("#") or s.startswith("|") or s.startswith("<p"):
            after_caption = False
            continue
        if s.startswith("*图"):
            after_caption = True
            continue
        if after_caption:
            after_caption = False
            continue
        if s.startswith("> "):
            continue
        total += len(re.findall(r"[\u4e00-\u9fff]", s))
    return total


def count_result_numbers(text: str) -> int:
    """只数带小数或百分号的“结果型”数值，并去重（避免年份/句对数/词表规模凑数）。"""
    text = re.sub(r"^#+.*$", " ", text, flags=re.MULTILINE)   # 去标题
    text = re.sub(r"\[[^\]]*\]", " ", text)                    # 去定位符/标签
    nums = {m.group(0).strip() for m in RESULT_NUM_RE.finditer(text)}
    return len(nums)


def normalize(text: str) -> str:
    return text.replace("：", ":")


def count_keywords(value: str) -> int:
    value = value.strip().strip("[]")
    return len([x for x in re.split(r"[,，;；]", value) if x.strip()])


# ---------------------------------------------------------------- 检查

def check_file(path: Path, level_override: str | None, strict: bool,
               abstract_flag: bool) -> Report:
    r = Report(path)
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        r.error("FILE", f"文件不存在：{path}")
        return r
    except UnicodeDecodeError:
        r.error("ENC", "文件不是 UTF-8；请先转码再运行")
        return r

    fm, body = split_frontmatter(text)
    r.meta = fm
    if not fm:
        r.error("FM", "缺少 YAML frontmatter（文件应以 --- 开头，包含 paper_id/title 等字段）")

    # --- 是否“仅摘要”模式
    scope = fm.get("source_scope", "").lower()
    r.abstract = abstract_flag or scope in {"abstract", "summary", "仅摘要"}

    # --- frontmatter
    for key in REQUIRED_FM:
        if not fm.get(key):
            r.error("FM", f"缺少必填字段：{key}")
    level = (level_override or fm.get("reading_level", "")).upper()
    if level not in SECTIONS:
        r.error("FM", f"reading_level 必须是 L1/L2/L3，当前为 {fm.get('reading_level')!r}")
        level = "L2"
    elif level_override and fm.get("reading_level") and fm["reading_level"].upper() != level:
        r.warn("FM", f"--level={level} 与 frontmatter 的 {fm['reading_level']} 不一致，按 {level} 检查")
    ptype = (fm.get("paper_type") or "").strip().lower()
    legacy = not ptype
    if legacy:
        ptype = "theory"
        r.warn("FM", "缺少 paper_type（theory/system/empirical/dataset/survey）；按 theory 处理，建议补填")
    elif ptype not in PAPER_TYPES:
        r.error("FM", f"paper_type 取值非法：{ptype!r}；应为 {'/'.join(PAPER_TYPES)}")
        ptype = "theory"
    r.meta["_paper_type"] = ptype
    audience = (fm.get("audience") or "undergrad").strip().lower()

    if r.abstract and level != "L1":
        r.warn("SCOPE", "仅摘要模式通常只用于 L1；完整笔记请用 --abstract 以外的模式")

    for key in ("created", "updated"):
        val = fm.get(key, "")
        if val and not DATE_RE.match(val):
            r.warn("FM", f"{key} 建议用 YYYY-MM-DD，当前为 {val!r}")
    if fm.get("paper_id") and path.stem != fm["paper_id"]:
        r.warn("NAME", f"文件名 {path.stem!r} 与 paper_id {fm['paper_id']!r} 不一致")
    if fm.get("keywords"):
        n_kw = count_keywords(fm["keywords"])
        if not 3 <= n_kw <= 6:
            r.warn("FM", f"keywords 建议 3–6 个，当前 {n_kw} 个")

    # --- 占位符
    placeholders = list(PLACEHOLDER_RE.finditer(text))
    if placeholders:
        samples = []
        for m in placeholders[:5]:
            line_no = text[:m.start()].count("\n") + 1
            samples.append(f"{m.group(0)!r}（第 {line_no} 行）")
        more = f" 等共 {len(placeholders)} 处" if len(placeholders) > 5 else ""
        r.error("PLACEHOLDER", f"残留占位符：{'、'.join(samples)}{more}")

    # --- 章节
    sections = split_sections(body)
    required = SECTIONS[level]
    missing = [f"## {n}. {title}" for n, title in required.items() if n not in sections]
    for item in missing:
        r.error("SECTION", f"缺少必填章节：{item}")
    known = set(range(14))
    extra = sorted(set(sections) - set(required) - known)
    if extra:
        r.warn("SECTION", f"存在未知章节：{extra}（确认不是模板残留）")

    # --- 第 0 节速览
    if 0 in sections:
        s0 = normalize(sections[0])
        for token in ("问题", "做法", "结果"):
            if token not in s0:
                r.error("SUMMARY", f"第 0 节缺少 “{token}”")
        if "为" not in s0 and "重要" not in s0:
            r.warn("SUMMARY", "第 0 节缺少“为什么重要”")

    # --- 领域导读（L2/L3）
    if level in ("L2", "L3") and "导读" not in body and "领域背景" not in body:
        r.warn("SUMMARY", "L2/L3 未见“导读/领域背景”：建议在 §0 前用 2–3 段介绍领域、三层问题与本文位置")

    # --- 读者标记与附录 1
    marks = re.findall(r"\$\^\{?\[(\d+)\]\}?\$", body)
    if marks and "附录 1" not in body and "术语解释" not in body and "术语与步骤解释" not in body:
        r.warn("STYLE", "正文有 <u>术语</u>$^{[n]}$ 标记，但未见“附录 1：术语与步骤解释”")
    elif marks:
        tail = body.split("附录 1", 1)[-1] if "附录 1" in body else body.split("术语解释", 1)[-1]
        missing = sorted({m for m in marks if f"[{m}]" not in tail})
        if missing:
            r.warn("STYLE", "附录 1 缺少标记 " + "、".join(f"[{m}]" for m in missing) + " 的解释")

    # --- 图注说明：坐标图要写横轴纵轴；示意图（方框/箭头/节点）要写构成要素
    if "<img src=" in body:
        has_axes = "横轴" in body and "纵轴" in body
        has_schematic = any(k in body for k in ("方框", "箭头", "节点", "框图", "示意图"))
        if not has_axes and not has_schematic:
            r.warn("STYLE", "正文有图片但未见图的说明：坐标图写明横轴/纵轴，示意图写明构成要素（方框/箭头等）与一句话结论")

    # --- 否定式对举
    if re.search(r"不是[^。；\n]{0,60}而是|并非[^。；\n]{0,60}而是", body):
        r.warn("STYLE", "正文出现“不是…而是…”式否定对举：建议改为正面陈述或拆句")

    # --- 虚拟变量基准组
    if re.search(r"D_\{?[A-Za-z]\}?\s*=\s*0[^。\n]{0,50}(?:即|就是|当作|视为|得到)[^。\n]{0,20}(?:基准组|对照组|参考组|基准季节)", body):
        r.warn("STYLE", "虚拟变量取 0 包含其他非基准组，不能等同基准组；基准组正规方程须由截距方程减去所有非基准虚拟变量方程（见 references/04）")

    # --- 模板栏目名进入正文
    if re.search(r"(?:读法是[，,]|读法为|其读法|含义是[，,]|推导动机是[，,])", body):
        r.warn("STYLE", "公式表格栏目名不得进入正文；直接写符号关系或解释（见 references/04）")

    # --- 分型理由不外显：类型只给结论，判型过程属于内部判断
    if re.search(r"分型依据|判型依据|类型为.{0,12}(?:因为|由于|依据)|故记为副型|因此记为副型|记为.{0,6}副型，|主型为.{0,12}(?:因为|由于)", body):
        r.warn("METHOD", "分型理由不写进笔记：frontmatter 与 §1 只给类型结论，判型依据由写作者内部判定（见 references/08 一）")

    # --- 定位符（去重）
    loc = count_locators(body, r.abstract)
    r.stats["locators"] = loc
    loc_min = ABSTRACT_LOCATOR_MIN if r.abstract else LOCATOR_MIN[level]
    if loc < loc_min:
        r.error("EVIDENCE", f"定位符 {loc} 个（去重后），低于下限 {loc_min}"
                            + ("（仅摘要模式）" if r.abstract else f"（{level}）"))

    # --- 第 5 节
    if 5 in sections:
        s5 = sections[5]
        n5 = count_result_numbers(s5)
        r.stats["section5_numbers"] = n5
        num_min = ABSTRACT_SECTION5_NUM_MIN if r.abstract else SECTION5_NUM_MIN[level]
        if n5 < num_min:
            r.error("EVIDENCE", f"第 5 节结果数值 {n5} 个（小数/百分号、去重后），"
                                f"低于下限 {num_min}" + ("（仅摘要模式）" if r.abstract else f"（{level}）"))
        if not r.abstract:
            s5n = normalize(s5)
            if "基线" not in s5n:
                (r.error if level in ("L2", "L3") else r.warn)(
                    "EVIDENCE", "第 5 节缺少基线对比（应出现“基线”及对比数值）")
            if level in ("L2", "L3") and not any(
                    k in s5n for k in ("消融", "对照", "鲁棒", "失败")):
                r.error("EVIDENCE", "第 5 节缺少消融/对照/鲁棒性/失败案例")
    else:
        r.stats["section5_numbers"] = 0

    # --- 第 4 节：按 paper_type 检查骨架（L2/L3）
    if level in ("L2", "L3") and 4 in sections:
        s4 = sections[4]
        # 重心小节不写死 4.3：empirical + theory 混合型会把重心顺延到 4.4（见 references/08 2.2）。
        # 判据是"标题含本型重心关键词"且"正文有逐式五列表（推导动机）"，两者都满足的第一个小节即重心；
        # 都不满足时退回 4.3，保持对旧笔记的兼容。
        sub_iter = list(re.finditer(r"^###\s*(4\.\d+)\s*(.*)$", s4, re.M))
        subs = []
        for idx, m in enumerate(sub_iter):
            end = sub_iter[idx + 1].start() if idx + 1 < len(sub_iter) else len(s4)
            subs.append((m.group(1), m.group(2).strip(), m.end(), s4[m.end():end]))
        core_keys = CORE_TITLE_KEYS.get(ptype, ("判据", "测量", "机制", "公式"))
        core = next((s for s in subs
                     if any(k in s[1] for k in core_keys) and "推导动机" in s[3]), None)
        if core is None:
            core = next((s for s in subs if s[0] == "4.3"), None)
        if core is None:
            r.error("METHOD", f"第 4 节缺少重心小节（{ptype} 型应为 "
                              f"{'/'.join(core_keys)} 类标题，见 references/08-paper-archetypes.md）")
        else:
            num43, title43, core_end, detail = core
            if ptype == "theory":
                if "公式" not in title43:
                    r.warn("METHOD", f"theory 型 {num43} 标题建议为“公式详解”，当前为 {title43!r}")
                if not any(k in s4 for k in ("$", "Eq.", "[Eq", "公式")):
                    r.warn("METHOD", "第 4 节未见公式；若论文有关键公式，请补 4.3 公式详解")
                else:
                    if ("含义" not in detail or "符号" not in detail
                            or not any(k in detail for k in ("来源", "思想", "动机"))):
                        r.error("METHOD", f"{num43} 公式详解需包含：公式含义、符号定义、思想来源")
                    if not re.search(rf"^####\s*{re.escape(num43)}\.0", detail, re.M):
                        r.error("METHOD", f"{num43} 缺少“{num43}.0 推导主线”小节（先说明公式如何串联）")
                    elif not any(k in detail for k in ("推导主线", "公式串联", "公式链")):
                        r.error("METHOD", f"{num43}.0 需写“推导主线/公式串联”（公式之间如何连接）")
                    if not any(k in detail for k in ("串联", "链条", "主线")):
                        r.error("METHOD", f"{num43} 推导主线需说明公式之间的串联关系")
                    if not any(k in detail for k in ("为什么", "动机")):
                        r.error("METHOD", f"{num43} 需逐式说明“为什么需要这一式”（推导动机）")
                    if detail.count("推导动机") < 2:
                        r.error("METHOD", f"{num43} 至少两个公式需写“推导动机”一行")
                    if detail.count("与相邻公式") < 2:
                        r.error("METHOD", f"{num43} 至少两个公式需要写明“与相邻公式的关系”")
                    if "推导过程" not in detail:
                        r.warn("METHOD", f"{num43} 未见“推导过程”块：若有推导，建议在每个公式表格下方（表格外）补齐")
                    for bad in ("这一步的必要性", "不构成循环论证", "值得注意的是", "显而易见"):
                        if bad in detail:
                            r.warn("STYLE", f"{num43} 推导中出现“{bad}”一类元话语/套话，建议改为论文式陈述")
                            break
            elif ptype in ("system", "empirical", "dataset"):
                if not any(k in title43 for k in ("机制", "形式化", "判据", "测量", "公式",
                                                  "误差指标", "误差传播", "指标定义", "数据质量")):
                    r.warn("METHOD", f"{ptype} 型 {num43} 标题建议含“机制/形式化/误差指标”等重心词，"
                                     f"当前为 {title43!r}")
                if "含义" not in detail or "符号" not in detail:
                    r.error("METHOD", f"{num43} 的判据/测量定义需含“含义”“符号”两行（读者要能估算取值范围）")
                if "推导动机" not in detail:
                    r.error("METHOD", f"{num43} 至少一个判据需写“推导动机”（为什么这样定义）")
                if "与相邻公式" not in detail:
                    r.error("METHOD", f"{num43} 至少一个判据需写明“与相邻公式的关系”")
                if not re.search(r"^#{2}\s*附录\s*\d+[：:]\s*关键推导", body, re.M):
                    r.error("METHOD", f"{ptype} 型需把完整推导放“附录 N：关键推导”，并在第 4 节明确指向它（附录编号按实际存在的部分顺延，不固定为 2）")
                if "读法" not in detail:
                    r.warn("METHOD", f"{num43} 判据建议给出“读法”（输入/输出/量纲或取值范围）")
                if not any(k in detail for k in ("形式化", "机制", "测量", "判据")):
                    r.error("METHOD", f"{num43} 需写清机制或形式化内容，不能只列公式")
            else:  # survey
                if "含义" not in detail and "判据" not in detail:
                    r.warn("METHOD", "survey 型 4.3 建议写清分类轴与证据分级")

    # --- 模型设定是否被整体下沉到附录 2（references/08 反向硬约束）
    # 只对 empirical 型生效：theory 型的 4.3 公式详解已经承担模型说明，system/dataset 型不适用
    if (level in ("L2", "L3") and 4 in sections and not r.abstract
            and ptype == "empirical"):
        s4_text = sections[4]
        _ap = re.search(r"^#{2}\s*附录\s*\d+[：:]\s*关键推导\s*$", body, re.M)
        ap2_text = body[_ap.end():] if _ap else ""
        s4_math = "\n".join(re.findall(r"\$\$[\s\S]*?\$\$", s4_text))
        s4_has_model = ("模型设定" in s4_text
                        or any(k in s4_math for k in SECTION4_PROCESS_KEYS))
        ap2_has_model = any(k in ap2_text for k in APPENDIX_MODEL_KEYS)
        sec_type = (fm.get("secondary_type") or "").strip().lower()
        if ap2_has_model and not s4_has_model:
            r.error("MODEL",
                    "模型设定只出现在附录 2，第 4 节未展示：读者只读 §4 无法说出状态变量、随机过程与闭式解构成。"
                    "请新增“4.2 模型设定”并就地展示模型式（见 references/08 反向硬约束与 2.2）")
        elif sec_type == "theory" and not re.search(
                r"^###\s*4\.\d+\s*模型设定", s4_text, re.M):
            r.warn("MODEL",
                   "secondary_type: theory 的笔记建议有独立的“4.2 模型设定”小节（见 references/08 2.2）")

    # --- 第 7 节批判
    if 7 in sections:
        s7 = normalize(sections[7])
        if level in ("L2", "L3"):
            if not re.search(r"^###\s*7\.1", s7, re.M):
                r.error("CRITIQUE", "第 7 节缺少 7.1“作者承认的局限（复述）”")
            if not re.search(r"^###\s*7\.2", s7, re.M):
                r.error("CRITIQUE", "第 7 节缺少 7.2“进一步的局限（补充）”")
            if "作者" not in s7 or "局限" not in s7:
                r.error("CRITIQUE", "第 7 节未复述作者承认的局限")
            if not any(k in s7 for k in ("进一步", "补充")):
                r.error("CRITIQUE", "第 7 节缺少“进一步局限”内容")
            if "优点" not in s7:
                r.warn("CRITIQUE", "第 7 节缺少优点与适用边界")
            if not any(k in s7 for k in ("威胁", "有效性", "可复现")):
                r.warn("CRITIQUE", "第 7 节缺少威胁有效性/可复现性")
        else:
            if not any(k in s7 for k in ("优点", "疑点")):
                r.error("CRITIQUE", "第 7 节缺少优点/疑点快评")
    else:
        r.error("CRITIQUE", "缺少第 7 节批判性评估")

    # --- 分型附加检查：覆盖矩阵、可读性、长度（带 paper_type 的笔记必检）
    if level in ("L2", "L3") and not r.abstract:
        if not legacy:
            if "覆盖矩阵" not in body:
                r.error("COVERAGE", "缺少“附录 N：贡献覆盖矩阵”（作者贡献逐条编号并映射到笔记位置；编号按实际存在的部分顺延）")
            else:
                cov_part = body.split("覆盖矩阵", 1)[1]
                rows = [l for l in cov_part.splitlines() if re.match(r"^\|\s*C\d", l.strip())]
                if len(rows) < 3:
                    r.warn("COVERAGE", f"覆盖矩阵的贡献行只有 {len(rows)} 条，确认是否逐条覆盖")
            if audience != "expert":
                if ptype in ("system", "empirical", "dataset") and "术语表" not in body:
                    r.error("READ", f"{ptype} 型需在导读后加“术语表”（5–10 条白话），读者不应靠猜缩写")
                bad_start = re.findall(r"^(本节(?:将|会|主要)|下面(?:将|介绍)|接下来(?:将|介绍))", body, re.M)
                if bad_start:
                    r.error("READ", "出现“本节将/下面将”式过渡句："
                            + "、".join(sorted(set(bad_start))))
                long_sents = []
                for para in re.split(r"\n\s*\n", body):
                    # 跳过表格、图片块、图注、行间公式：它们不是"句子"
                    if para.lstrip().startswith(("|", "<p", "*图", "$$")):
                        continue
                    para = re.sub(r"^\s*\$\$[\s\S]*?\$\$\s*$", "", para, flags=re.M)
                    for sent in re.split(r"[。！？；]", para):
                        if len(re.findall(r"[\u4e00-\u9fff]", sent)) > 60:
                            long_sents.append(sent.strip()[:24])
                if long_sents:
                    r.warn("READ", f"有 {len(long_sents)} 句超过 90 汉字（本科可读建议单句 ≤70）："
                            f"{long_sents[0]}…")
        # --- 中文语感（去 AI 味）：标点密度与禁用词
        cjk_all = len(re.findall(r"[\u4e00-\u9fff]", body))
        if cjk_all > 0:
            def _sty(code, msg):
                if legacy:
                    r.warn(code, msg)
                else:
                    r.error(code, msg)

            dash2 = body.count("——")
            if dash2 > STYLE_DASH_MAX:
                _sty("STYLE", f"出现破折号（——）{dash2} 处，应改为逗号、句号或括号（见 references/09）")
            semi = body.count("；")
            colon = body.count("：")
            semi_k = 1000.0 * semi / cjk_all
            colon_k = 1000.0 * colon / cjk_all
            r.stats["semi_per_k"] = round(semi_k, 1)
            r.stats["colon_per_k"] = round(colon_k, 1)
            if semi_k > STYLE_SEMI_PER_K:
                _sty("STYLE", f"分号 {semi} 个（{semi_k:.1f}/千字），上限 {STYLE_SEMI_PER_K}；"
                              f"并列改逗号或拆句")
            if colon_k > STYLE_COLON_PER_K:
                _sty("STYLE", f"冒号 {colon} 个（{colon_k:.1f}/千字），上限 {STYLE_COLON_PER_K}；"
                              f"只保留清单引导与图注")
            for w in BANNED_PHRASES:
                if w in body:
                    _sty("STYLE", f"出现禁用的电报式或口语化表述：{w}（见 references/09 3.1）")
            refs = set(re.findall(r"Eq\.\s*\((\d+)\)", body))
            tags = set(re.findall(r"\\tag\{(\d+)\}", body))
            if refs and not tags:
                _sty("METHOD", "正文引用了 Eq. (n)，但行间公式没有可见编号；用 \\tag{n} 或公式后紧跟（n）")
            elif refs and not refs.issubset(tags):
                missing = "、".join(sorted(refs - tags, key=int))
                r.warn("METHOD", f"Eq. ({missing}) 没有对应的公式编号（\\tag）")
            if "\\dagger" in body and "共轭转置" not in body:
                r.warn("STYLE", "出现 †（共轭转置）但全文没有解释；首次出现给一句白话或写入符号表")
            sus = [w for w in SUSPECT_GRAMMAR if w in body]
            if sus:
                r.warn("STYLE", "疑似成分残缺或搭配矛盾：" + "、".join(sus)
                       + "（逐句过 04 的句子完整性五问）")
            if re.search(r"扫[^。；，]{0,30}网格", body):
                r.warn("STYLE", "出现“扫……网格”式直译；写成“把取值逐一组合试跑，共 N 组，取最好的一次”")
            if re.search(r"、\s*(?:以及|并且)", body):
                r.warn("STYLE", "顿号与并列连词“以及/并且”叠用（如“A、B、以及 C”）：连词前不加顿号（见 references/09 2.1）")
            if re.search(r"部分可观(?!测)", body):
                _sty("STYLE", "“部分可观”是截断词，改成“部分可观测”（“可观”是形容词，词义不同）")
            if re.search(r"[A-Za-z]+\s*一侧", body):
                r.warn("STYLE", "出现“英文词＋一侧”式混用框架；改为“本文……，对照方法……”")
            if re.search(r"报\s*(?:\d|首次|Cohen)", body) or "各报" in body:
                r.warn("STYLE", "单字“报”作动词不规范；写成“报告/给出/以……为准”")
            prose = "\n".join(l for l in body.split("\n")
                               if "：" in l and not l.lstrip().startswith(("*", "#", "|", ">", "（译")))
            if prose.count("：") > 2:
                r.warn("STYLE", f"正文冒号 {prose.count('：')} 个，偏多；能断句就断，冒号只留图注与清单引导")
            if re.search(r"报告(?:首次|单次|第一次)", body) or re.search(r"取\s*\d+\s*次最优(?!的)", body):
                r.warn("STYLE", "报告/取 后面缺具体量；写“报告首次运行的成绩”“取 5 次中最优的一次”")
            pack = [w for w in PACKAGING_WORDS if w in body]
            if pack:
                r.warn("STYLE", "出现疑似自造包装词：" + "、".join(pack)
                       + "（核对原文措辞，见 references/04 措辞溯源）")
            hits = [w for w in STYLE_AI_WORDS if w in body]
            if hits:
                r.warn("STYLE", "出现 AI 腔词：" + "、".join(hits[:8])
                       + ("…" if len(hits) > 8 else "") + "（见 references/09）")
            if "我补充" in body:
                r.warn("STYLE", "出现“我补充”；标注补充内容的标题与正文一律用“补充”，不用第一人称（见 references/04）")
            bad_rel = re.search(r"^#+.*(?:与本人研究的关系|与我的研究的关系|对我研究的启示)", body, re.M)
            if bad_rel:
                r.warn("STYLE", "研究启示部分的标题应写“研究启示”，不用“与本人/我的研究的关系”等第一人称措辞（见 references/04）")

        n = estimate_body_cjk(body)
        r.stats["body_cjk"] = n
        try:
            pages = float(fm.get("paper_pages"))
        except (TypeError, ValueError):
            pages = None
        if pages and pages > 0:
            lo, hi = int(pages * PAGES_PER_CHAR[0]), int(pages * PAGES_PER_CHAR[1])
            r.stats["pages_band"] = (lo, hi)
            if n < lo:
                r.warn("LENGTH", f"正文约 {n} 字，原文 {pages:g} 页，按每页 250–700 字应不少于 {lo} 字；覆盖不足，补核心内容")
            elif n > hi:
                r.warn("LENGTH", f"正文约 {n} 字，原文 {pages:g} 页，按每页 250–700 字不宜超过 {hi} 字；删重复句或移入附录")

    # --- L3：复现计划与公式核查
    if level == "L3":
        s9 = sections.get(9, "")
        if s9:
            if "```python" not in s9.lower():
                r.error("REPRO", "第 9 节复现计划缺少 ```python 代码块")
            elif not re.search(r"\b(import|def)\b", s9):
                r.error("REPRO", "第 9 节 Python 代码缺少 import/def，疑似伪代码")
            if "NotImplementedError" in s9:
                r.error("REPRO", "第 9 节代码仍是模板占位（NotImplementedError），请替换为实际实现")
            if "运行" not in normalize(s9):
                r.warn("REPRO", "第 9 节复现计划缺少运行命令")
            for key in ("验收", "证伪"):
                if key not in normalize(s9):
                    r.warn("REPRO", f"第 9 节复现计划缺少“{key}”")
        s10 = sections.get(10, "")
        if s10 and not any(k in s10 for k in ("公式", "符号", "推导")):
            r.warn("REPRO", "第 10 节建议包含公式/符号/推导核查内容")

    # --- 标签使用
    if "[原文]" not in body:
        r.warn("TAG", "未使用 [原文] 标签；关键事实建议标注来源")
    if not any(tag in body for tag in ("[推断]", "[外部", "[疑问]")):
        r.warn("TAG", "未区分 [推断]/[外部]/[疑问]；请区分证据与判断")

    # --- 公式渲染
    if re.search(r"\\text\{[^}]*[\u4e00-\u9fff][^}]*\}", body):
        r.warn("RENDER", "数学模式内出现中文（\\text{} 含 CJK），KaTeX/MathJax 可能解析失败；请把中文移到公式外")
    if re.search(r"^\$\$.+\$\$$", body, re.M):
        r.warn("RENDER", "存在单行 $$...$$ 行间公式；建议改为多行 $$（$$ 单独占行）")

    return r


# ---------------------------------------------------------------- 路径与输出

def expand_paths(paths: list[str]) -> tuple[list[Path], list[Path]]:
    files: list[Path] = []
    path_errors: list[Path] = []
    for p in paths:
        path = Path(p)
        if path.is_dir():
            for f in sorted(path.rglob("*.md")):
                if f.name.lower() in SKIP_NAMES or f.name.startswith(SKIP_PREFIXES):
                    continue
                files.append(f)
        elif path.is_file():
            files.append(path)
        else:
            path_errors.append(path)
    return files, path_errors


def render(r: Report, strict: bool) -> tuple[str, int]:
    lines = [f"== check_note: {r.path} =="]
    scope = "仅摘要" if r.abstract else "全文"
    lines.append(
        f"级别 {r.meta.get('reading_level', '?')} | 范围 {scope}"
        f" | 定位符 {r.stats.get('locators', 0)}"
        f" | 第5节数值 {r.stats.get('section5_numbers', 0)}"
    )
    for e in r.errors:
        lines.append(f"  [错误] {e}")
    for w in r.warnings:
        lines.append(f"  [警告] {w}")
    failed = bool(r.errors) or (strict and bool(r.warnings))
    lines.append(
        f"结果：{'未通过' if failed else '通过'}"
        f"（{len(r.errors)} 个错误，{len(r.warnings)} 个警告）"
    )
    return "\n".join(lines), 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="文献阅读笔记自检")
    parser.add_argument("paths", nargs="+", help="笔记 .md 文件或笔记目录")
    parser.add_argument("--level", choices=["L1", "L2", "L3"], help="覆盖 frontmatter 的阅读级别")
    parser.add_argument("--abstract", action="store_true", help="仅摘要卡模式（放宽定位符/数值下限）")
    parser.add_argument("--strict", action="store_true", help="警告也视为失败")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args(argv)

    files, path_errors = expand_paths(args.paths)
    if not files:
        if path_errors:
            print("路径错误：以下路径不存在：", file=sys.stderr)
            for p in path_errors:
                print(f"  - {p}", file=sys.stderr)
        else:
            print("错误：没有找到可检查的 .md 笔记。", file=sys.stderr)
        return 2

    reports = [check_file(f, args.level, args.strict, args.abstract) for f in files]

    if args.json:
        payload = {
            "files": [
                {
                    "file": str(r.path),
                    "meta": r.meta,
                    "abstract": r.abstract,
                    "stats": r.stats,
                    "errors": r.errors,
                    "warnings": r.warnings,
                    "passed": not r.errors and not (args.strict and r.warnings),
                }
                for r in reports
            ],
            "path_errors": [str(p) for p in path_errors],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for r in reports:
            text, _ = render(r, args.strict)
            print(text)
        for p in path_errors:
            print(f"[错误] 路径不存在：{p}")

    if path_errors:
        return 2
    return 0 if all(not (r.errors or (args.strict and r.warnings)) for r in reports) else 1


if __name__ == "__main__":
    sys.exit(main())

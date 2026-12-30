#!/usr/bin/env python3
"""
firewall_check.py — 素材隔离墙与成稿基础体检脚本

零第三方依赖（仅 Python 3 标准库），自动完成 6 项检查：
1. 精确汉字字数统计（[\u4e00-\u9fff]）及可选字数区间校验
2. 知识库连续汉字片段查重（默认 8-gram 重合 → FAIL）
3. 显式禁词清单检查（--ban-terms 命中 → FAIL）与语料独有高频词泄漏预警（WARN）
4. AI 高频模板人名/地名与惊悚套话检测（WARN）
5. 篇内专名共用字/近音撞名初检（--names → WARN）
6. 段落时间线/历法/数量锚点速览 + 传统信仰联网核验提醒（辅助核对农历、黄历、干支、时辰、更次、传统计数与信仰体系）

用法示例：
  python3 scripts/firewall_check.py --target ./out/第01篇.md --corpus knowledge-base/corpus/group-a --min-chars 3000 --max-chars 5000
  python3 scripts/firewall_check.py --target ./out/第01篇.md --ban-terms "黑水村,张老汉" --names "周明远,周明涛,桂芝,桂珍"
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

CN_RE = re.compile(r"[\u4e00-\u9fff]")
SKIP_FILENAMES = {"readme.md", "readme.zh-cn.md", "changelog.md", "license", "notice.md"}

TIME_ANCHOR_RE = re.compile(
    r"(?:"
    r"(?:19|20)\d{2}年(?:\d{1,2}月(?:\d{1,2}[日号])?)?"
    r"|(?:闰)?(?:正月|腊月|冬月|农历[一二三四五六七八九十冬腊正]+月|阴历[一二三四五六七八九十冬腊正]+月)(?:初[一二三四五六七八九十]|十[一二三四五六七八九]|廿[一二三四五六七八九]?|三十)?"
    r"|闰[一二三四五六七八九十冬腊正]+月"
    r"|(?:[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥](?:年|月|日|时)?)"
    r"|(?:大年三十|除夕|头七|二七|三七|四七|五七|六七|七七|断七|百日|小祥|大祥|中元|盂兰盆|清明|冬至|夏至|春分|秋分|立春|立秋|大雪|小寒|大寒|霜降|惊蛰|谷雨|小年|元宵|重阳|鬼节)"
    r"|(?:子时|丑时|寅时|卯时|辰时|巳时|午时|未时|申时|酉时|戌时|亥时|一更|二更|三更|四更|五更|初更|半夜|午夜|子夜|凌晨|拂晓|天亮前|傍晚|黄昏)"
    r"|(?:[一二三四五六七八九十两\d]{1,2}点(?:半|整|[零一二三四五六七八九十\d]{1,3}分)?)"
    r"|(?:第[一二三四五六七八九十两\d]+(?:天|晚|夜|日|宿|年|次))"
    r"|(?:[一二三四五六七八九十两半\d]+(?:年|个月|天|宿|晚|夜|小时|分钟)(?:前|后|多|来)?)"
    r"|(?:虚岁|周岁|黄历|老黄历|通书|冲煞|彭祖百忌|建除|太岁|本命年|犯太岁|属[鼠牛虎兔龙蛇马羊猴鸡狗猪])"
    r"|(?:昨天|昨晚|今早|今晚|当晚|次日|第二天|第三天|隔天|那晚|那天)"
    r")"
)

QTY_ANCHOR_RE = re.compile(
    r"(?:[一二三四五六七八九十百千万两半\d]+(?:个人|楼|层|间|双|只|口|碗|副|炷|根|张|块|步|声|下|人|岁|两|斤|丈|尺|寸|米|里))"
)

BELIEF_ANCHOR_RE = re.compile(
    r"(?:道士|道长|道观|正一|全真|火居|斋醮|科仪|和尚|僧人|寺庙|超度|地藏|盂兰盆|"
    r"出马仙|保家仙|堂口|胡黄白柳灰|端公|傩戏|神婆|阴阳先生|风水先生|堪舆|白事先生|"
    r"城隍|土地公|土地庙|土地爷|灶王|灶君|门神|妈祖|关公|财神|判官|黑白无常|孟婆|阎王|太岁|祖师爷|"
    r"祠堂|牌位|灵位|神龛|供桌|供品|上香|烧香|纸钱|冥币|黄纸|符箓|八卦镜|桃木剑|朱砂|做七|守灵|入殓|下葬|配冥婚|冲喜)"
)

CALENDAR_WEB_TRIGGER_RE = re.compile(
    r"(?:(?:19|20)\d{2}年|闰[一二三四五六七八九十冬腊正]+月|[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥](?:年|月|日|时)?|"
    r"黄历|老黄历|通书|冲煞|彭祖百忌|虚岁|周岁|头七|二七|三七|四七|五七|六七|七七|断七|"
    r"(?:农历|阴历)?(?:正月|腊月|冬月|[一二三四五六七八九十]+月)(?:初[一二三四五六七八九十]|十[一二三四五六七八九]|廿[一二三四五六七八九]?|三十)|"
    r"子时|丑时|寅时|卯时|辰时|巳时|午时|未时|申时|酉时|戌时|亥时|一更|二更|三更|四更|五更|十六两)"
)

AI_TEMPLATE_NAMES = [
    "林晚", "陈默", "苏晴", "陆沉", "顾言", "周明", "张大山", "李建国", "王翠花",
    "黑水村", "青石镇", "槐树村", "雾隐村", "白骨岭", "老槐树巷",
]

AI_HORROR_CLICHES = [
    "寒意顺着脊背", "空气仿佛凝固", "瞳孔骤缩", "倒吸一口凉气", "令人毛骨悚然",
    "直冲天灵盖", "莫名的寒意", "莫名的恐惧", "说不出的诡异", "不由自主地打了个寒颤",
    "汗毛倒竖", "一股凉意从脚底",
]

COMMON_PHRASE_STOPWORDS = {
    "不知道", "的时候", "什么事", "怎么回", "么回事", "没有什", "有什么", "一个人",
    "这个人", "那个人", "的时候", "一瞬间", "不知道", "看起来", "听起来", "走过去",
    "转过头", "回过头", "抬起头", "低下头", "站起来", "坐下来", "说不出", "忍不住",
    "不一样", "差不多", "没想到", "不可能", "为什么", "怎么样", "是不是", "能不能",
    "还是没", "已经不", "看着我", "看着他", "看着她", "告诉我", "对自己", "一下子",
    "越来越", "一点也", "一句话", "这一刻", "那一刻", "这时候", "那时候", "第二天",
    "半夜里", "村子里", "房间里", "屋子里", "院子里", "走廊里", "黑暗中", "声音从",
}


def strip_markdown(text: str) -> str:
    text = re.sub(r"\A---[\s\S]*?---\s*", "", text)
    text = re.sub(r"```[\s\S]*?```", "", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"(?m)^#{1,6}\s+", "", text)
    text = re.sub(r"(?m)^>\s?", "", text)
    text = re.sub(r"\*\*|__|`|~~", "", text)
    return text


def hanzi_stream(text: str) -> str:
    return "".join(CN_RE.findall(text))


def collect_files(path_str: str) -> List[Path]:
    p = Path(path_str)
    if not p.exists():
        raise FileNotFoundError(f"路径不存在：{path_str}")
    if p.is_file():
        return [p]
    files: List[Path] = []
    for root, dirs, filenames in os.walk(p):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d != "styles")
        for name in sorted(filenames):
            if name.startswith(".") or name.startswith("._"):
                continue
            if name.lower() in SKIP_FILENAMES:
                continue
            if re.search(r"\.(md|txt|markdown)$", name, re.IGNORECASE):
                files.append(Path(root) / name)
    return sorted(files)


def find_ngram_overlaps(target_hz: str, corpus_hz: str, n: int) -> List[str]:
    if len(target_hz) < n or len(corpus_hz) < n:
        return []
    target_index: Dict[str, List[int]] = {}
    for i in range(len(target_hz) - n + 1):
        gram = target_hz[i : i + n]
        target_index.setdefault(gram, []).append(i)

    # 在语料里扫描命中区间并合并相邻重叠
    matched_intervals: List[Tuple[int, int]] = []
    for j in range(len(corpus_hz) - n + 1):
        gram = corpus_hz[j : j + n]
        if gram in target_index:
            if matched_intervals and j <= matched_intervals[-1][1]:
                matched_intervals[-1] = (matched_intervals[-1][0], max(matched_intervals[-1][1], j + n))
            else:
                matched_intervals.append((j, j + n))

    spans: List[str] = []
    seen: Set[str] = set()
    for start, end in matched_intervals:
        span = corpus_hz[start:end]
        if span not in seen:
            seen.add(span)
            spans.append(span)
    return spans


def extract_distinctive_terms(corpus_items: List[Tuple[str, str]]) -> Dict[str, str]:
    """
    从语料中提取单篇高频、跨篇稀缺的 2-3 字中文片段（常为特定人名/地名/专属道具）。
    返回：{term: source_filename}
    """
    doc_freq: Counter[str] = Counter()
    per_doc_counts: List[Tuple[str, Counter[str]]] = []

    for fname, hz in corpus_items:
        c: Counter[str] = Counter()
        for k in (2, 3):
            for i in range(len(hz) - k + 1):
                seg = hz[i : i + k]
                if seg in COMMON_PHRASE_STOPWORDS:
                    continue
                c[seg] += 1
        # 仅保留在单篇出现 >= 4 次的候选
        filtered = Counter({w: cnt for w, cnt in c.items() if cnt >= 4})
        per_doc_counts.append((fname, filtered))
        for w in filtered:
            doc_freq[w] += 1

    n_docs = len(corpus_items)
    max_df = 1 if n_docs <= 4 else max(1, int(n_docs * 0.25))
    distinctive: Dict[str, str] = {}

    for fname, counts in per_doc_counts:
        # 优先保留 3 字词，避免同时报它的 2 字子串
        candidates = [w for w, _ in counts.most_common(40) if doc_freq[w] <= max_df]
        kept: List[str] = []
        for w in sorted(candidates, key=len, reverse=True):
            if any(w in longer for longer in kept):
                continue
            kept.append(w)
            distinctive.setdefault(w, fname)
    return distinctive


def check_name_collisions(names: List[str]) -> List[Dict[str, str]]:
    clean = [n.strip() for n in names if n.strip()]
    issues: List[Dict[str, str]] = []
    for i in range(len(clean)):
        for j in range(i + 1, len(clean)):
            a, b = clean[i], clean[j]
            if a == b:
                issues.append({"pair": f"{a} / {b}", "reason": "完全重名"})
                continue
            shared = set(a) & set(b)
            if len(a) >= 2 and len(b) >= 2 and a[-1] == b[-1]:
                issues.append({"pair": f"{a} / {b}", "reason": f"末字相同「{a[-1]}」（听感易混）"})
            elif len(a) >= 3 and len(b) >= 3 and a[:2] == b[:2]:
                issues.append({"pair": f"{a} / {b}", "reason": f"前两字相同「{a[:2]}」（极易串人）"})
            elif shared and len(a) >= 2 and len(b) >= 2 and not (len(a) == 3 and len(b) == 3 and a[0] == b[0] and len(shared) == 1):
                issues.append({"pair": f"{a} / {b}", "reason": f"共用字「{''.join(sorted(shared))}」"})
    return issues


def extract_consistency_anchors(text: str) -> Tuple[List[Dict[str, Any]], List[str], List[str]]:
    """逐段抽取时间/历法/数量锚点，并汇总触发联网核验的历法与传统信仰词汇。"""
    paragraphs = [p.strip() for p in re.split(r"\n+", text) if CN_RE.search(p)]
    anchors: List[Dict[str, Any]] = []
    calendar_hits: List[str] = []
    belief_hits: List[str] = []
    for idx, p in enumerate(paragraphs, start=1):
        times = list(dict.fromkeys(m.group(0) for m in TIME_ANCHOR_RE.finditer(p)))
        qtys = list(dict.fromkeys(m.group(0) for m in QTY_ANCHOR_RE.finditer(p)))
        beliefs = list(dict.fromkeys(m.group(0) for m in BELIEF_ANCHOR_RE.finditer(p)))
        qtys = [q for q in qtys if not any(q in t for t in times)]
        for m in CALENDAR_WEB_TRIGGER_RE.finditer(p):
            if m.group(0) not in calendar_hits:
                calendar_hits.append(m.group(0))
        for b in beliefs:
            if b not in belief_hits:
                belief_hits.append(b)
        if times or qtys or beliefs:
            anchors.append({"para": idx, "time": times, "qty": qtys, "belief": beliefs})
    return anchors, calendar_hits, belief_hits


def main() -> int:
    parser = argparse.ArgumentParser(description="素材隔离墙自动化查重与成稿基础体检（纯 Python 3）")
    parser.add_argument("--target", required=True, help="待检测成稿路径（.md / .txt）")
    parser.add_argument("--corpus", help="可选：风格语料目录或文件（用于 n-gram 重合与专名泄漏检测）")
    parser.add_argument("--ban-terms", default="", help="可选：逗号分隔的显式禁词清单（如 DNA 第 16 节）")
    parser.add_argument("--names", default="", help="可选：逗号分隔的本篇专名清单（用于篇内撞字/近音初检）")
    parser.add_argument("--ngram", type=int, default=8, help="连续汉字重合判定阈值（默认 8 字）")
    parser.add_argument("--min-chars", type=int, default=None, help="可选：目标最少汉字数")
    parser.add_argument("--max-chars", type=int, default=None, help="可选：目标最多汉字数")
    parser.add_argument("--no-anchors", action="store_true", help="隐藏段落时间/数量一致性锚点速览")
    parser.add_argument("--json", action="store_true", help="输出机器可读 JSON")
    args = parser.parse_args()

    target_path = Path(args.target)
    if not target_path.exists():
        print(f"成稿文件不存在：{args.target}", file=sys.stderr)
        return 2

    target_text = strip_markdown(target_path.read_text(encoding="utf-8", errors="replace"))
    target_hz = hanzi_stream(target_text)
    cn_chars = len(target_hz)

    fails: List[Dict[str, Any]] = []
    warns: List[Dict[str, Any]] = []

    # 1. 字数区间检查
    if args.min_chars is not None and cn_chars < args.min_chars:
        warns.append({"type": "word_count", "detail": f"汉字数 {cn_chars} 低于下限 {args.min_chars}"})
    if args.max_chars is not None and cn_chars > args.max_chars:
        warns.append({"type": "word_count", "detail": f"汉字数 {cn_chars} 高于上限 {args.max_chars}"})

    # 2. 显式禁词检查
    ban_terms = [t.strip() for t in re.split(r"[,，\n]", args.ban_terms) if t.strip()]
    for term in ban_terms:
        cnt = target_text.count(term)
        if cnt > 0:
            fails.append({"type": "ban_term", "term": term, "count": cnt, "detail": f"命中显式禁词「{term}」({cnt} 次)"})

    # 3. 语料隔离墙查重
    corpus_checked = 0
    if args.corpus:
        try:
            corpus_files = collect_files(args.corpus)
        except FileNotFoundError as exc:
            print(str(exc), file=sys.stderr)
            return 2

        corpus_items: List[Tuple[str, str]] = []
        for fp in corpus_files:
            if fp.resolve() == target_path.resolve():
                continue
            raw = strip_markdown(fp.read_text(encoding="utf-8", errors="replace"))
            hz = hanzi_stream(raw)
            corpus_items.append((fp.name, hz))
            overlaps = find_ngram_overlaps(target_hz, hz, args.ngram)
            for span in overlaps:
                fails.append(
                    {
                        "type": "ngram_overlap",
                        "source": fp.name,
                        "length": len(span),
                        "span": span,
                        "detail": f"与语料《{fp.name}》连续重合 {len(span)} 字：「{span}」",
                    }
                )
        corpus_checked = len(corpus_items)

        if corpus_items:
            distinctive = extract_distinctive_terms(corpus_items)
            for term, src in distinctive.items():
                if term in target_hz:
                    warns.append(
                        {
                            "type": "corpus_distinctive_term",
                            "source": src,
                            "term": term,
                            "detail": f"命中语料《{src}》独有高频片段「{term}」（请确认非原人名/地名/道具泄漏）",
                        }
                    )

    # 4. AI 模板名与惊悚套话检查
    for name in AI_TEMPLATE_NAMES:
        if name in target_text:
            warns.append({"type": "ai_template_name", "term": name, "detail": f"出现 AI 高频模板名/地名「{name}」"})
    for cliche in AI_HORROR_CLICHES:
        if cliche in target_text:
            warns.append({"type": "ai_cliche", "term": cliche, "detail": f"出现常见 AI 惊悚套话「{cliche}」"})

    # 5. 篇内专名撞字初检
    if args.names:
        name_list = [n.strip() for n in re.split(r"[,，\n]", args.names) if n.strip()]
        for issue in check_name_collisions(name_list):
            warns.append({"type": "name_collision", **issue, "detail": f"专名撞字风险：{issue['pair']}（{issue['reason']}）"})

    # 6. 时间/历法/数量与传统信仰锚点速览（辅助前后一致性与联网核验）
    if args.no_anchors:
        anchors, calendar_hits, belief_hits = [], [], []
    else:
        anchors, calendar_hits, belief_hits = extract_consistency_anchors(target_text)

    status = "FAIL" if fails else ("WARN" if warns else "PASS")
    result = {
        "target_file": target_path.name,
        "cn_chars": cn_chars,
        "corpus_files_checked": corpus_checked,
        "ngram_threshold": args.ngram,
        "status": status,
        "fail_count": len(fails),
        "warn_count": len(warns),
        "fails": fails,
        "warns": warns,
        "anchors": anchors,
        "web_verify_hints": {
            "calendar_almanac": calendar_hits,
            "traditional_belief": belief_hits,
        },
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if fails else 0

    print(f"\n隔离墙与基础体检：{target_path.name}")
    print(f"精确汉字数：{cn_chars} 字" + (f" ｜ 对比语料：{corpus_checked} 篇（{args.ngram}-gram）" if args.corpus else ""))
    print(f"总体状态：{status}（FAIL {len(fails)} ｜ WARN {len(warns)}）")
    print("-" * 64)
    if fails:
        print("🔴 FAIL（必须处理后才能交付）：")
        for item in fails:
            print(f"  - {item['detail']}")
    if warns:
        print("🟡 WARN（建议人工核查）：")
        for item in warns:
            print(f"  - {item['detail']}")
    if not fails and not warns:
        print("🟢 未发现语料重合、禁词命中或常见模板风险。")
    if anchors:
        print("-" * 64)
        print("🧭 时间/历法/数量/信仰锚点速览（逐段核对，见 references/logic-self-check.md）：")
        for a in anchors:
            parts = []
            if a["time"]:
                parts.append("时间历法:" + "、".join(a["time"]))
            if a["qty"]:
                parts.append("数量:" + "、".join(a["qty"]))
            if a["belief"]:
                parts.append("信仰:" + "、".join(a["belief"]))
            print(f"  P{a['para']:02d}  " + " ｜ ".join(parts))
    if calendar_hits or belief_hits:
        print("-" * 64)
        print("🌐 联网自检提醒（当前 Agent 若可联网，请主动检索核实以下历法/信仰要素，切忌凭记忆硬猜）：")
        if calendar_hits:
            print("  - 农历/黄历/历法计数：" + "、".join(calendar_hits))
        if belief_hits:
            print("  - 传统信仰/宗教/礼俗：" + "、".join(belief_hits))
    print("")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

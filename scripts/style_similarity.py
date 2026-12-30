#!/usr/bin/env python3
"""
style_similarity.py — 中国民俗灵异短篇风格基线与相似度回归脚本

零第三方依赖（仅 Python 3 标准库），支持：
1. --baseline              计算语料库的 15 项风格基线（均值与 σ），无需伪造 --target
2. --write-manifest <path> 生成可追溯的 knowledge-base/manifest.json（含 sha256 与汉字数）
3. --target <file>         将成稿与语料基线逐项比对，输出 PASS / WARN / FAIL

用法示例：
  python3 scripts/style_similarity.py --corpus knowledge-base/corpus/group-a --baseline --write-manifest knowledge-base/manifest.json
  python3 scripts/style_similarity.py --corpus knowledge-base/corpus/group-a --target ./out/第01篇.md
  python3 scripts/style_similarity.py --corpus knowledge-base/corpus/group-a --target ./out/第01篇.md --tolerance 0.2 --json
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

CN_RE = re.compile(r"[\u4e00-\u9fff]")
DIALOGUE_RE = re.compile(r'[「『“"]([^」』”"]*)[」』”"]')
SENT_SPLIT_RE = re.compile(r"(?<=[。！？!?…])")
PARA_SPLIT_RE = re.compile(r"\n+")

SKIP_FILENAMES = {"readme.md", "readme.zh-cn.md", "changelog.md", "license", "notice.md"}

COMPARE_KEYS: List[Tuple[str, str, str]] = [
    ("avg_sentence_len", "平均句长", "num"),
    ("sd_sentence_len", "句长标准差", "num"),
    ("avg_para_len", "平均段长", "num"),
    ("sd_para_len", "段长标准差", "num"),
    ("dialogue_ratio", "对白字数占比", "pct"),
    ("dialogue_para_ratio", "含对白段落占比", "pct"),
    ("p_comma_per1k", "逗号/千字", "num"),
    ("p_period_per1k", "句号/千字", "num"),
    ("p_ellipsis_per1k", "省略号/千字", "num"),
    ("p_dash_per1k", "破折号/千字", "num"),
    ("p_question_per1k", "问号/千字", "num"),
    ("pronoun_i_per1k", "「我」/千字", "num"),
    ("pronoun_he_per1k", "「他」/千字", "num"),
    ("pronoun_she_per1k", "「她」/千字", "num"),
    ("char_ttr", "字符丰富度 TTR", "num"),
]


def count_cn(text: str) -> int:
    return len(CN_RE.findall(text))


def strip_markdown(text: str) -> str:
    text = re.sub(r"\A---[\s\S]*?---\s*", "", text)
    text = re.sub(r"```[\s\S]*?```", "", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"(?m)^#{1,6}\s+", "", text)
    text = re.sub(r"(?m)^>\s?", "", text)
    text = re.sub(r"(?m)^\s*[-*+]\s+", "", text)
    text = re.sub(r"\*\*|__|`|~~", "", text)
    return text


def mean(xs: List[float]) -> float:
    return sum(xs) / len(xs) if xs else 0.0


def sd(xs: List[float]) -> float:
    if len(xs) < 2:
        return 0.0
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def measure(raw_text: str) -> Dict[str, Any]:
    text = strip_markdown(raw_text)
    cn_chars = CN_RE.findall(text)
    cn_total_raw = len(cn_chars)
    cn_total = cn_total_raw or 1

    sentences = [s.strip() for s in SENT_SPLIT_RE.split(text) if count_cn(s) > 0]
    paragraphs = [p.strip() for p in PARA_SPLIT_RE.split(text) if count_cn(p) > 0]

    sentence_lens = [float(count_cn(s)) for s in sentences]
    para_lens = [float(count_cn(p)) for p in paragraphs]

    dialogue_cn = 0
    dialogue_paras = 0
    for p in paragraphs:
        hit = False
        for m in DIALOGUE_RE.finditer(p):
            n = count_cn(m.group(1))
            dialogue_cn += n
            if n > 0:
                hit = True
        if hit:
            dialogue_paras += 1

    def per1k(pattern: str) -> float:
        return (len(re.findall(pattern, text)) / cn_total) * 1000.0

    uniq_chars = len(set(cn_chars))
    bigrams = {cn_chars[i] + cn_chars[i + 1] for i in range(max(0, len(cn_chars) - 1))}

    first = sentences[0] if sentences else ""
    if re.search(r'[「『“"]', first[:6]):
        first_type = "对白"
    elif re.search(r"[？?]", first):
        first_type = "疑问"
    elif re.search(r"[！!]", first):
        first_type = "感叹"
    else:
        first_type = "陈述"

    last = sentences[-1].strip() if sentences else ""
    if "…" in last or "..." in last:
        last_type = "留白"
    elif re.search(r"[？?]", last):
        last_type = "疑问"
    elif re.search(r"[！!]", last):
        last_type = "感叹"
    else:
        last_type = "陈述"

    return {
        "cn_chars": cn_total_raw,
        "sentences": len(sentences),
        "avg_sentence_len": round(mean(sentence_lens), 2),
        "sd_sentence_len": round(sd(sentence_lens), 2),
        "paragraphs": len(paragraphs),
        "avg_para_len": round(mean(para_lens), 2),
        "sd_para_len": round(sd(para_lens), 2),
        "dialogue_ratio": round(dialogue_cn / cn_total, 4),
        "dialogue_para_ratio": round(dialogue_paras / (len(paragraphs) or 1), 4),
        "p_comma_per1k": round(per1k(r"，"), 1),
        "p_period_per1k": round(per1k(r"。"), 1),
        "p_question_per1k": round(per1k(r"[？?]"), 1),
        "p_exclaim_per1k": round(per1k(r"[！!]"), 1),
        "p_ellipsis_per1k": round(per1k(r"…|\.\.\."), 1),
        "p_dash_per1k": round(per1k(r"——"), 1),
        "pronoun_i_per1k": round(per1k(r"我"), 1),
        "pronoun_he_per1k": round(per1k(r"他"), 1),
        "pronoun_she_per1k": round(per1k(r"她"), 1),
        "char_ttr": round(uniq_chars / (len(cn_chars) or 1), 4),
        "bigram_count": len(bigrams),
        "first_sentence_type": first_type,
        "last_sentence_type": last_type,
    }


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


def verdict(corpus_mean: float, corpus_sd: float, target: float, tolerance: float) -> Tuple[str, Optional[float], float]:
    if corpus_mean == 0:
        return ("PASS", 0.0, tolerance) if target == 0 else ("WARN", None, tolerance)
    dev = (target - corpus_mean) / abs(corpus_mean)
    abs_dev = abs(dev)
    sd_ratio = abs(corpus_sd / corpus_mean)
    eff_tol = max(tolerance, min(sd_ratio * 1.5, 0.45))
    if abs_dev <= eff_tol:
        tag = "PASS"
    elif abs_dev <= eff_tol * 2:
        tag = "WARN"
    else:
        tag = "FAIL"
    return tag, dev, eff_tol


def display_width(s: str) -> int:
    w = 0
    for ch in s:
        w += 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
    return w


def rpad(s: str, width: int) -> str:
    return s + " " * max(0, width - display_width(s))


def lpad(s: str, width: int) -> str:
    return " " * max(0, width - display_width(s)) + s


def fmt(val: Any, kind: str) -> str:
    if val is None:
        return "-"
    if kind == "pct":
        return f"{val * 100:.1f}%"
    return str(val)


def write_manifest(corpus_root: Path, corpus_records: List[Dict[str, Any]], manifest_path: Path) -> None:
    groups_map: Dict[str, List[Dict[str, Any]]] = {}
    base = corpus_root if corpus_root.is_dir() else corpus_root.parent
    for rec in corpus_records:
        fp: Path = rec["path"]
        rel = fp.relative_to(base) if base in fp.parents else Path(fp.name)
        group_id = rel.parts[0] if len(rel.parts) > 1 else base.name
        groups_map.setdefault(group_id, []).append(
            {
                "name": str(rel).replace("\\", "/"),
                "sha256": rec["sha256"],
                "cn_chars": rec["m"]["cn_chars"],
            }
        )

    manifest = {
        "corpus_version": 1,
        "updated": dt.date.today().isoformat(),
        "groups": [
            {"id": gid, "label": gid, "count": len(items), "files": items}
            for gid, items in sorted(groups_map.items())
        ],
    }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="中国民俗灵异短篇风格基线与相似度回归测试（纯 Python 3，零依赖）"
    )
    parser.add_argument("--corpus", required=True, help="语料目录或单个文件（.md / .txt）")
    parser.add_argument("--target", help="待检测成稿路径；省略并加 --baseline 时仅计算语料基线")
    parser.add_argument("--baseline", action="store_true", help="仅输出语料基线（均值与 ±σ）")
    parser.add_argument("--tolerance", type=float, default=0.15, help="默认相对容差（默认 0.15）")
    parser.add_argument("--write-manifest", dest="write_manifest", help="自动写出 manifest.json 的目标路径")
    parser.add_argument("--json", action="store_true", help="输出机器可读 JSON")
    args = parser.parse_args()

    if not args.target and not args.baseline:
        parser.error("请提供 --target <成稿> 进行比对，或使用 --baseline 仅计算语料基线。")

    try:
        corpus_files = collect_files(args.corpus)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    if not corpus_files:
        print(f"语料目录里没有找到有效的 .md / .txt 文件：{args.corpus}", file=sys.stderr)
        return 2

    corpus_records: List[Dict[str, Any]] = []
    for fp in corpus_files:
        raw = fp.read_text(encoding="utf-8", errors="replace")
        corpus_records.append(
            {
                "path": fp,
                "file": fp.name,
                "sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16],
                "m": measure(raw),
            }
        )

    if args.write_manifest:
        write_manifest(Path(args.corpus), corpus_records, Path(args.write_manifest))

    total_chars = sum(r["m"]["cn_chars"] for r in corpus_records)

    # 基线模式
    if args.baseline and not args.target:
        rows = []
        for key, label, kind in COMPARE_KEYS:
            vals = [float(r["m"][key]) for r in corpus_records]
            digits = 4 if kind == "pct" else 2
            rows.append(
                {
                    "key": key,
                    "label": label,
                    "kind": kind,
                    "corpus_mean": round(mean(vals), digits),
                    "corpus_sd": round(sd(vals), digits),
                }
            )
        result = {
            "mode": "baseline",
            "corpus_files": len(corpus_records),
            "corpus_names": [r["file"] for r in corpus_records],
            "corpus_total_chars": total_chars,
            "manifest_written": args.write_manifest or None,
            "rows": rows,
        }
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0

        print(f"\n语料基线：{len(corpus_records)} 篇，共 {total_chars} 汉字")
        if len(corpus_records) < 3:
            print("⚠ 语料少于 3 篇，基线尚不稳定：σ 仅供参考。")
        if args.write_manifest:
            print(f"已写入语料清单：{args.write_manifest}")
        print("")
        print(f"{rpad('指标', 18)}{lpad('语料均值', 12)}{lpad('±σ', 10)}")
        print("-" * 42)
        for r in rows:
            print(f"{rpad(r['label'], 18)}{lpad(fmt(r['corpus_mean'], r['kind']), 12)}{lpad(fmt(r['corpus_sd'], r['kind']), 10)}")
        print("")
        return 0

    # 比对模式
    target_path = Path(args.target)
    if not target_path.exists():
        print(f"成稿文件不存在：{args.target}", file=sys.stderr)
        return 2

    target_metrics = measure(target_path.read_text(encoding="utf-8", errors="replace"))
    rows = []
    counts = {"PASS": 0, "WARN": 0, "FAIL": 0}

    for key, label, kind in COMPARE_KEYS:
        vals = [float(r["m"][key]) for r in corpus_records]
        mu = mean(vals)
        sigma = sd(vals)
        tag, dev, eff_tol = verdict(mu, sigma, float(target_metrics[key]), args.tolerance)
        counts[tag] += 1
        digits = 4 if kind == "pct" else 2
        rows.append(
            {
                "key": key,
                "label": label,
                "kind": kind,
                "corpus_mean": round(mu, digits),
                "corpus_sd": round(sigma, digits),
                "target": target_metrics[key],
                "deviation": None if dev is None else round(dev, 4),
                "tolerance": round(eff_tol, 4),
                "verdict": tag,
            }
        )

    summary = {
        "mode": "compare",
        "corpus_files": len(corpus_records),
        "corpus_names": [r["file"] for r in corpus_records],
        "corpus_total_chars": total_chars,
        "target_file": target_path.name,
        "target_chars": target_metrics["cn_chars"],
        "target_first_sentence_type": target_metrics["first_sentence_type"],
        "target_last_sentence_type": target_metrics["last_sentence_type"],
        "counts": counts,
        "rows": rows,
    }

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 1 if counts["FAIL"] > 0 else 0

    print(f"\n语料：{len(corpus_records)} 篇，共 {total_chars} 汉字")
    print(f"成稿：{target_path.name}，{target_metrics['cn_chars']} 汉字")
    if len(corpus_records) < 3:
        print("⚠ 语料少于 3 篇，基线不可靠：σ 无意义，判定仅供参考。")
    print("")
    print(
        f"{rpad('指标', 18)}{lpad('语料均值', 12)}{lpad('±σ', 10)}"
        f"{lpad('成稿', 11)}{lpad('偏差', 10)}  判定"
    )
    print("-" * 70)
    for r in rows:
        dev_str = "-" if r["deviation"] is None else f"{r['deviation'] * 100:+.1f}%"
        print(
            f"{rpad(r['label'], 18)}{lpad(fmt(r['corpus_mean'], r['kind']), 12)}"
            f"{lpad(fmt(r['corpus_sd'], r['kind']), 10)}{lpad(fmt(r['target'], r['kind']), 11)}"
            f"{lpad(dev_str, 10)}  {r['verdict']}"
        )
    print("-" * 70)
    print(
        f"PASS {counts['PASS']} ｜ WARN {counts['WARN']} ｜ FAIL {counts['FAIL']}"
        f"  （默认容差 {args.tolerance * 100:.0f}%，语料高方差项自动放宽）"
    )
    print(f"首句类型：「{target_metrics['first_sentence_type']}」 ｜ 结尾类型：「{target_metrics['last_sentence_type']}」\n")

    if counts["FAIL"] > 0:
        print("存在 FAIL 项：先区分「真跑偏（改稿）」「有意选择（留档理由）」还是「语料 σ 过大（应分组重抽 DNA）」。\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

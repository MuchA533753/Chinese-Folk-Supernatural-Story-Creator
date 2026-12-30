# 风格相似度回归测试指南（`scripts/style_similarity.py`）

## 定位

`templates/story-evaluation.md` 是**人工定性评审**，`scripts/style_similarity.py` 是**机器定量测量**。两者互补：
- 人工能察觉“味道不对”，但说不清偏在哪；
- 脚本能精确报出“平均句长偏了 +32%、省略号密度偏了 -60%”，但不知道这是不是有意为之。

**顺序：先跑脚本，再做人工评审。**

---

## 常用命令（纯 Python 3，零第三方依赖）

```bash
# 1. EXTRACT 阶段：只算语料基线（均值 + σ），并顺手生成 manifest.json
python3 scripts/style_similarity.py \
  --corpus knowledge-base/corpus/group-a \
  --baseline \
  --write-manifest knowledge-base/manifest.json

# 2. CREATE / COMPARE 阶段：把成稿和语料基线逐项比对
python3 scripts/style_similarity.py \
  --corpus knowledge-base/corpus/group-a \
  --target ./out/第01篇.md

# 3. 机器可读 JSON / 调整容差（默认 15%）
python3 scripts/style_similarity.py \
  --corpus knowledge-base/corpus/group-a \
  --target ./out/第01篇.md \
  --tolerance 0.20 --json
```

- 自动递归读取 `.md` / `.txt` / `.markdown`，并自动忽略 `README*.md`、`manifest.json` 及隐藏文件。
- 退出码：比对模式存在 `FAIL` 项时为 `1`，否则为 `0`。

---

## 15 项核心指标解读

| 指标 | 反映维度 | 明显偏离时常见原因 |
|---|---|---|
| 平均句长 / 句长标准差 | 句式节奏 | 太整齐像说明文，或全碎句缺呼吸感 |
| 平均段长 / 段长标准差 | 段落呼吸 | 段落过于均匀，缺少短段压迫感 |
| 对白字数占比 / 含对白段落占比 | 对白密度与分布 | 过高像纯剧本，过低像纯散文旁白 |
| 逗号 / 句号 / 问号 / 省略号 / 破折号（每千字） | 标点指纹 | 中文极强风格信号；破折号飙升往往是 AI 味冒头 |
| 「我」「他」「她」（每千字） | 叙事视角与距离 | 人称比例变化通常意味着视角或亲疏距离漂移 |
| 字符丰富度 TTR | 用词密度 | 过低 = 词穷重复；过高 = 生僻词/华丽形容词堆砌 |

---

## 读数三条铁律

1. **PASS 不等于好故事**：指标全绿只说明统计上像，不代表故事好看或逻辑成立。
2. **先看语料的 σ，再怪成稿**：如果语料自身 σ 极大，说明样本混杂了不同风格——应回 `corpus-intake.md` 分组重抽，不要靠改稿迁就混乱基线。
3. **FAIL 分两种**：真跑偏（回炉改稿） vs. 有意偏离（例如本篇特意选了新手法，在评估表注明理由即可）。

> **指标是诊断仪表盘，不是刷分目标函数。**

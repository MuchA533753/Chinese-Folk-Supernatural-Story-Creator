# 知识库放置说明（`knowledge-base/`）

这里默认不提交个人故事样本。准备提炼源时，请按以下目录结构放置，或调用 Skill 时直接指定你的 Obsidian / FlowUs / 本地 Markdown 目录：

```text
knowledge-base/
├── README.md
├── manifest.json             # 运行 style_similarity.py --write-manifest 自动生成
├── corpus/
│   ├── group-a/              # 同作者 / 同系列的一组完整短篇（.md / .txt）
│   └── group-b/              # 另一组风格（可选，切勿混放）
├── control/                  # 可选：同题材其他作者的对照语料（2–5 篇）
└── styles/                   # 产出的 Narrative DNA Profile 默认保存位置
```

## 放置建议
- 直接放**完整短篇正文**，剔除目录、版权页、广告水印与残篇。
- 数量门槛：`< 3 篇` 仅作初步观察，`3–7 篇` 标暂定，`8–15 篇` 可提炼稳定 DNA。
- 详细清洗与分组协议见 `references/corpus-intake.md`。

## 最高红线
本目录下所有故事默认属于 `STYLE_SOURCE`（只学“怎么写”），除非你在创作时明确授权，否则其中的人物、地名、鬼怪、禁忌组合与桥段绝不能进入新故事。

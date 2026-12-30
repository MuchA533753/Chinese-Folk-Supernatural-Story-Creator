# 中国民俗灵异短篇创作 Skill / Chinese Folk Supernatural Story Creator

**Version / 版本：V1.0**

[中文详细说明](README.zh-CN.md) | [English](#english)

一个面向**中国民俗、中国民间传统灵异短篇**的渐进式 Agent Skill：从你的故事知识库提炼可迁移的 **Narrative DNA** 与**量化风格基线**，通过**素材隔离墙**杜绝旧故事换皮，并结合知识库风格动态推荐**「经典 / 热门 / 创新」悬疑写作手法与开场钩子（支持多选）**，产出高质量原创短篇与自动化双脚本体检。

An Agent Skill for creating original short supernatural fiction rooted in Chinese folklore and everyday life. It extracts reusable **Narrative DNA** and a **15-metric quantitative style baseline** from your corpus, enforces a strict **material-isolation firewall** (both rule-based and script-verified), dynamically recommends **Classic / Trending / Innovative** suspense techniques & hooks (multi-select), and checks drafts with zero-dependency Python 3 scripts.

---

## 核心能力 / Core Capabilities

- **方法与素材物理隔离**：知识库仅作 `STYLE_SOURCE`（教“怎么写”），新故事仅取 `STORY_SOURCE`（写全新主题）；提供 `scripts/firewall_check.py` 自动排查连续 n-gram 重合与专名泄漏。
- **可验证的风格迁移**：支持对照语料差集（分离 `A独占` 作者签名、`GENRE` 题材惯例与 `NEVER` 负空间）、`scripts/style_similarity.py` 15 项中文风格量化回归，以及 `TEST` 跨题材迁移验证。
- **三档悬疑手法与钩子菜单（支持多选）**：在创作前结合知识库 DNA 强项与 `NEVER` 负空间，动态推荐 **经典 / 热门 / 创新** 开场钩子与悬疑推进手法，供用户多选组合，告别单一模板。
- **中国民俗真实性与去 AI 味工艺**：内置 A/B/C 三层民俗证据分级，针对性拦截“村口老人百科式剧透”、规则与感官后果悬空、AI 惊悚套话及模板人名/撞音问题。
- **出厂前基本逻辑、历法与传统信仰自检**：内置 8 项底线闸门（时间/算术、空间/物理、规则自洽、信息权限、动机冲突、伏笔闭环、**中国传统农历/黄历/干支/时辰更次/做七虚岁等历法计算**、**道/佛/民间传统信仰与地域体系检验**），支持 Agent 联网核验协议，并由 `firewall_check.py` 自动逐段抽取时间/历法/信仰锚点并发出联网核验提醒。
- **渐进式披露 + 下游深度盲审衔接**：精简主文件 `SKILL.md` 按模式按需加载 `references/`；重要定稿可再通过 Handoff 契约移交独立 `short-story-integrity-reviewer` 做 8 专项深层盲审。

---

## 项目结构 / Project Layout

```text
Chinese-Folk-Supernatural-Story-Creator/
├── SKILL.md                             # 精简核心路由、硬红线与执行流水线
├── scripts/                             # 零依赖 Python 3 校验脚本
│   ├── style_similarity.py              # 15 项风格基线、manifest 生成与相似度回归
│   └── firewall_check.py                # 隔离墙 n-gram 查重、禁词/模板名与精确字数
├── references/                          # 按模式按需加载的模块化规则
│   ├── corpus-intake.md                 # 语料摄入、分组门槛与逐篇观察卡协议
│   ├── narrative-dna-framework.md       # 12 维度框架 + 民俗 8 机制 + DNA 污染自检
│   ├── control-corpus.md                # 对照语料差集（A独占 / GENRE / NEVER）
│   ├── suspense-hooks-menu.md           # 经典 / 热门 / 创新悬疑手法与钩子菜单（多选）
│   ├── folk-authenticity.md             # A/B/C 三层民俗真实性边界
│   ├── chinese-prose-craft.md           # 中文去 AI 味工艺与 Bad/Good 对照
│   ├── originality-firewall.md          # 素材隔离墙与人工 10 项终检
│   ├── logic-self-check.md              # 出厂前 8 项逻辑、传统历法黄历与信仰自检闸门（含联网核验）
│   ├── style-similarity.md              # 量化风格指标解读指南
│   ├── transfer-test.md                 # 跨题材迁移测试协议
│   └── downstream-handoff.md            # 下游独立逻辑盲审/有声审计衔接契约
├── templates/                           # 观察卡、DNA Profile、Story Brief、Evaluation
└── knowledge-base/                      # 语料与产出 DNA 预留目录
```

---

## 快速校验命令 / Quick Scripts (Python 3, Zero Dependencies)

```bash
# 1. 计算语料风格基线并生成 manifest.json
python3 scripts/style_similarity.py --corpus knowledge-base/corpus/group-a --baseline --write-manifest knowledge-base/manifest.json

# 2. 成稿隔离墙查重 + 精确汉字数 + 模板名/套话/撞字检查
python3 scripts/firewall_check.py --target ./out/story.md --corpus knowledge-base/corpus/group-a --min-chars 3000 --max-chars 5000

# 3. 成稿量化风格回归测试
python3 scripts/style_similarity.py --corpus knowledge-base/corpus/group-a --target ./out/story.md
```

---

## 文档 / Documentation

- [中文详细说明](README.zh-CN.md)
- [项目说明](PROJECT.md)
- [更新记录](CHANGELOG.md)
- [使用与版权声明](NOTICE.md)

## English

Chinese Folk Supernatural Story Creator **V1.0** is a portable, progressive-disclosure `SKILL.md` package compatible with Antigravity, Claude Code, Codex, Cursor, and other Agent Skill hosts. Read `SKILL.md` for mode routing (`EXTRACT`, `CREATE`, `COMPARE`, `REVISE`, `TEST`) and strict separation between stylistic DNA (`STYLE_SOURCE`) and original story material (`STORY_SOURCE`).

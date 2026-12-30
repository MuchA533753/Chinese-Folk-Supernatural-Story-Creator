# Changelog

## V1.0 (2026-12-29)

面向工程落地、可验证性与创作多样性的重大升级版本。核心原则不变（知识库只教“怎么写”，绝不教“写什么”），全面补齐渐进式披露、可执行校验、悬疑手法扩展与下游协作接口。

### 新增
- **`references/suspense-hooks-menu.md`**：扩展「经典 / 热门 / 创新」三档开场钩子（9 种）与中段/结尾悬疑手法（9 种），支持结合知识库 DNA（`CORE / COMMON / NEVER`）动态推荐并由用户多选组合，附防过载与免打断快车道规则。
- **`references/logic-self-check.md`**：新增出厂前 8 项基本逻辑、中国传统历法黄历与传统信仰自检闸门（覆盖时间/算术、空间/物理状态、规则设定自洽、信息权限、人物动机、伏笔双向回收、农历/闰月/干支/黄历/十二时辰与五更/做七虚岁计算、道佛民间信仰防串台），并明确定义 **Agent 联网搜索核验协议与离线安全降级策略**。
- **`scripts/firewall_check.py`**（纯 Python 3，零依赖）：素材隔离墙自动化查重与基础体检脚本，支持连续汉字 n-gram 重合检测（FAIL）、显式禁词拦截（FAIL）、语料独有高频词泄漏预警、精确汉字字数统计、AI 模板名/惊悚套话检测、篇内专名撞字初检，以及**逐段抽取时间/历法/数量/信仰锚点速览与 `🌐 联网自检提醒`**。
- **`scripts/style_similarity.py`**（纯 Python 3，零依赖）：替代原测试版 Node 脚本（兼容 macOS/Linux 默认环境），提供 15 项中文风格指标回归、独立 `--baseline` 基线计算、自动 `--write-manifest` 生成 `manifest.json`，并自动跳过 `README.md` 等非语料文档。
- **`references/chinese-prose-craft.md`**：中文民俗灵异去 AI 味实战工艺指南（反“村口老人百科式剧透”、规则与可见感官后果接通、禁 AI 惊悚套话与模板人名地名、兼顾有声防撞音，附 Bad vs. Good 对照）。
- **`references/corpus-intake.md`、`references/control-corpus.md`、`references/style-similarity.md`、`references/transfer-test.md`**：正式收编语料摄入协议、对照语料差集（`A独占 / GENRE / NEVER` 负空间）、量化风格回归与跨题材迁移测试（`TEST` 模式）。
- **`references/downstream-handoff.md`**：明确与独立逻辑质检 Skill（`short-story-integrity-reviewer`）和有声审计 Skill（`audio-adaptation-audit`）的职责边界与盲审交接契约。
- **`templates/sample-observation-card.md`**：单篇样本 `METHOD / CONTENT` 双栏物理隔离观察卡，支持大语料分批/并行提炼。

### 优化
- **`SKILL.md` 架构瘦身**：从 532 行（测试版 659 行）精简至 ~136 行路由与硬红线入口，彻底消除主文件与 `references/` 的重复，实现按模式按需加载（Progressive Disclosure）。
- **精炼 Frontmatter `description`**：清晰列出适用模式与明确的非触发边界。
- **统一目录命名**：将 DNA 默认保存路径统一为 `knowledge-base/styles/`，修复原 `kb/styles/` 与 `knowledge-base/` 不一致问题。
- **全面升级模板**：`narrative-dna-profile.md`、`story-brief.md`、`story-evaluation.md` 同步整合手法选单、规则-感官接通表、双脚本校验与负空间检查。

---

## V0.1 (2026-08-25)

首个公开项目版本。

### 已包含
- 中国民俗灵异短篇 Narrative DNA 提炼
- `STYLE_SOURCE` / `STORY_SOURCE` 素材隔离机制
- 12 维度叙事分析框架与民俗真实性 A/B/C 分级
- 原创性隔离墙与基础 `Story Brief` / `Story Evaluation` 模板

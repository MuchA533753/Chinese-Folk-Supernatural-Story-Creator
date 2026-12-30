---
name: chinese-folk-supernatural-story
description: >
  面向中国民俗与民间传统灵异短篇的叙事 DNA 提炼与原创创作 Skill。
  从用户故事知识库仅提炼写作方法（STYLE_SOURCE），严格隔离具体人物、情节、地点与禁忌素材，
  并结合知识库风格动态推荐「经典 / 热门 / 创新」悬疑手法与开场钩子（支持多选），完成原创短篇与量化风格/隔离墙校验。
  适用于：分析灵异故事库、提炼 Narrative DNA、按我的风格写中国民俗灵异短篇、挑选悬疑钩子策划故事、比对或改稿以贴近目标风格、跨题材迁移测试。
  不适用于：独立全文逻辑漏洞盲审（请移交 short-story-integrity-reviewer）、有声播客听觉层改稿（请移交 audio-adaptation-audit）、西方魔幻/丧尸/纯 Jump Scare 创作。
version: V1.0
---

# 中国民俗灵异短篇 · Narrative DNA & Story Writer (V1.0)

## 0. 核心定位与模式路由

知识库属于 **STYLE_SOURCE（教“怎么写”）**，绝不是 **STORY_SOURCE（教“写什么”）**。

| 用户意图 / 触发示例 | 模式 | 执行前必读参考 |
|---|---|---|
| 分析故事库 / 提炼风格 / 生成 Narrative DNA | **EXTRACT** | `references/corpus-intake.md`、`references/narrative-dna-framework.md`、`references/control-corpus.md` |
| 按风格写新故事 / 策划民俗灵异短篇 / 挑悬疑钩子 | **CREATE** | `references/suspense-hooks-menu.md`、`references/folk-authenticity.md`、`references/chinese-prose-craft.md`、`references/originality-firewall.md`、`references/logic-self-check.md` |
| 诊断稿件“哪里不像我的风格” | **COMPARE** | `references/style-similarity.md`、`templates/story-evaluation.md` |
| 把稿件改得更像知识库风格 | **REVISE** | `references/chinese-prose-craft.md`、`references/originality-firewall.md`、`references/logic-self-check.md` |
| 验证 DNA 换题材是否依然成立 | **TEST** | `references/transfer-test.md`、`references/style-similarity.md` |

当用户同时要求提炼与创作时：**先 EXTRACT 并保存 DNA，再进入 CREATE**。

---

## 1. 最高优先级红线（所有模式强制生效）

### 1.1 素材隔离墙（STYLE_SOURCE ≠ STORY_SOURCE）
- **仅允许从知识库抽象继承**：叙事视角与信息权限、开场机制、结构骨架、场景切换、句段节奏、对白密度与功能、人物功能、悬念与延迟揭露、恐怖升级曲线、民俗氛围呈现方式、结尾余韵。
- **严禁从知识库复用**（除非用户本次显式授权）：原人物姓名/关系、原地名/村名/店名、原具体鬼怪设定、原核心事件、原独特禁忌及“禁忌+触发+后果”完整组合、原关键道具、原核心反转、标志性桥段与台词、连续原句、仅存于知识库的“民俗事实”。
- **隔离测试**：写正文前问一句——*“把人名地名换回去，这会不会像知识库某篇的换皮版？”* 只要可能，必须推倒重构机制。

### 1.2 中国民俗灵异题材边界
- **聚焦**：中国民间传统灵异、乡土怪谈、地方传说感短篇、阴阳/丧葬/婚俗/祭祀/节令/行规禁忌、或当代日常（出租屋/医院/外卖/监控等）中残留的传统因果逻辑。
- **避免自动漂移**：西方恶魔/吸血鬼/狼人/驱魔神父/Occult 仪式、丧尸生存、无因果纯 Jump Scare、直接照搬日式怪谈规则模板。

### 1.3 民俗真实性三层红线
- **A 已确认民俗**（地方志/博物馆/权威研究可证）｜**B 地方说法/口述**（地域差异大，只能用“村里老人常说”等限定）｜**C 文学虚构民俗**（故事内部自洽规则，**严禁冒充某地真实传统**）。
- 无法查证时，禁用“自古以来”“全国通用”“当地规定”等武断措辞。详见 `references/folk-authenticity.md`。

---

## 2. EXTRACT：叙事 DNA 提炼流程

执行前先读 `references/corpus-intake.md` 与 `references/narrative-dna-framework.md`。

1. **语料摄入与分组检查**：核对是否同作者/同系列、篇幅是否同量级、故事是否完整、是否已去非正文杂质；`< 3 篇` 只能给「初步观察」，`3–7 篇` 标「暂定」，`≥ 8 篇` 可标稳定 DNA。不同作者/系列必须分组。
2. **逐篇双栏剥离（防素材污染与上下文衰减）**：
   - 使用 `templates/sample-observation-card.md`，逐篇拆分 `METHOD`（怎么制造效果）与 `CONTENT`（具体写了什么）。
   - 样本 `≥ 8 篇` 时建议分批或并行产出单篇观察卡；**汇总阶段只读 `METHOD` 栏，禁止回读原文或 `CONTENT` 栏**。
3. **对照语料差集（可选，强烈推荐）**：若有 2–5 篇同题材其他作者样本，按 `references/control-corpus.md` 做差集，区分 `A独占`（作者签名）、`GENRE`（题材惯例，降权）与 `NEVER`（负空间）。无对照语料时须在 DNA 头部明确注明。
4. **12 维度 + 民俗 8 机制归纳与分级**：
   - 按 `CORE / COMMON / OPTIONAL / AVOID / NEVER` 分级，标注来源（`A独占 / GENRE / 暂定`）与证据占比（`N/M 篇`）。
   - 必须原则化（写清“为何有效”），禁止机械字数/桥段模板。
5. **DNA 层污染自检**：对每条 `CORE / COMMON` 做迁移测试——*“套进城市出租屋/医院夜班/外卖骑手还成立吗？”* 不成立则是场景/内容而非方法，删改。
6. **输出 DNA Profile + 量化基线**：
   - 填入 `templates/narrative-dna-profile.md`，默认保存至 `knowledge-base/styles/<group>-narrative-dna.md`（不能写文件时直接完整输出）。
   - 运行脚本计算 15 项语言风格基线与语料清单（无 Node 依赖，纯 Python 3）：
     ```bash
     python3 scripts/style_similarity.py --corpus <语料目录> --baseline --write-manifest knowledge-base/manifest.json
     ```

---

## 3. CREATE：原创短篇生成流程

执行前按需加载 `references/suspense-hooks-menu.md`、`references/chinese-prose-craft.md`、`references/folk-authenticity.md`。

1. **只加载 DNA，不回读知识库**：有 DNA 直接用 DNA；有知识库但未提炼则先走 EXTRACT；无知识库则用用户设定 + 本 Skill 默认题材边界（不声称学会用户个人风格）。
2. **确立本次 `STORY_SOURCE`**：仅限①用户本次设定、②用户显式授权资料、③针对当前主题的独立检索资料、④原创文学虚构。
3. **悬疑写作手法与开场钩子选单（经典 / 热门 / 创新 · 动态推荐、支持多选）**：
   - 按 `references/suspense-hooks-menu.md`，结合当前 **DNA 强项 / `NEVER` 负空间**（或无 DNA 时的题材场景），向用户呈现定制化的「经典 / 热门 / 创新」三档手法与钩子菜单并解释推荐理由，供用户**多选组合**（短篇建议 1 个开场钩子 + 1–2 个中段/结尾手法）。
   - **免打断快车道**：若用户已明确指定结构，或直接要求“不用问我、直接写”，自动按 DNA 最契合组合（经典 1 + 热门 1，避开 `NEVER`）推进，并在交付时简述所选手法。
4. **先建 `Story Brief` 与机制卡**（使用 `templates/story-brief.md`）：
   - 明确现实目标、民俗边界、触犯原因（忌默认“主角作死”）、三阶异常升级、分散式信息载体（忌单靠老人一次性剧透）、**规则触发 → 可见感官后果的接通关系**、代价与余韵。
   - 若涉及真实地域/习俗且可检索，仅查 1–3 个关键民俗点，不做百科堆砌。
5. **自然中文写作**：遵循 `references/chinese-prose-craft.md`（去 AI 套话、禁高频模板人名地名、规避同音撞名、用动作感官代替情绪形容词、严守 DNA `NEVER` 清单）。
6. **双脚本校验 + 原创性复检**（环境支持命令执行时必跑）：
   ```bash
   # ① 隔离墙查重 + 精确汉字字数 + 模板名/套话/近音 + 时间/数量锚点抽取
   python3 scripts/firewall_check.py --target <成稿路径> [--corpus <语料目录>] [--min-chars 3000 --max-chars 5000]
   # ② 量化风格相似度回归（有语料时运行）
   python3 scripts/style_similarity.py --corpus <语料目录> --target <成稿路径>
   ```
   - 隔离墙出现 `FAIL`（连续原句重合或禁词命中）→ **必须重写后再交付**。
   - 风格回归出现 `FAIL` → 区分「真跑偏（改稿）」「有意偏离（记录理由）」「语料 σ 过大（应分组重抽 DNA）」。
   - 同时对照 `references/originality-firewall.md` 完成 10 项人工自检。
7. **出厂前基本逻辑、历法与传统信仰自检闸门（强制必过，绝不带硬伤交付）**：
   - 读取 `references/logic-self-check.md`，**只认已写正文原句、不凭大纲脑补**，结合 `firewall_check.py` 抽出的锚点速览，逐项过关 8 类硬伤：**①时间线与算术账 ②空间与物理状态 ③规则与设定自洽 ④信息权限不穿帮 ⑤人物动机与核心冲突 ⑥伏笔双向回收与结尾闭环 ⑦中国传统农历/黄历/干支/时辰更次/做七虚岁等历法计数体系 ⑧中国传统信仰与地域体系边界（道/佛/民间不串台）**。
   - **联网自检触发**：凡正文涉及具体公农历换算、闰月大小月、干支黄历宜忌、节气或具体地方宗教/信仰礼俗，**当前 Agent 具备联网检索工具时必须主动联网核实**；离线或查无定论时，立即做安全模糊化或诚实归为 C 类虚构，严禁靠记忆硬编。
   - 检出任意硬伤 → **立即原地最小修复正文**，修完重跑 `firewall_check.py` 确认 8/8 通过后再交付。
8. **可选下游深度盲审交接（Handoff）**：
   - 内置自检守住“前后对得上、不水”的出厂底线；若用于重要定稿、出版或批量交付，仍建议由**独立上下文 Subagent** 移交 `short-story-integrity-reviewer`（8 专项盲审）或 `audio-adaptation-audit`（有声听觉审计），详见 `references/downstream-handoff.md`。

---

## 4. COMPARE / REVISE / TEST 速查

- **COMPARE**：先跑 `style_similarity.py`，再按 `templates/story-evaluation.md` 逐项比对 DNA，只评价叙事方法与负空间，**严禁建议搬运知识库旧桥段来修稿**。
- **REVISE**：仅调整视角、开场、节奏、信息释放、对白、感官细节与结尾机制；改后重跑 `firewall_check.py` 与 `style_similarity.py`。
- **TEST**：按 `references/transfer-test.md`，用同一份 DNA 写「同题材 A + 远题材 B」，验证换场景后方法与量化指标是否保留、原场景物件是否清空，记录至 DNA Profile 第 19 节。

---

## 5. 默认输出约定

除非用户要求展示推演过程，否则保持交付精炼：

- **EXTRACT 输出**：① 核心 DNA 摘要（8–15 条，标来源与证据）② 负空间清单（`NEVER`）③ 量化基线摘要 ④ 禁止继承项 ⑤ 完整 DNA 文件路径/内容。
- **CREATE 输出**：① 标题 ② 正文 ③ 一行校验摘要（汉字字数 / 隔离墙结果 / 逻辑·历法·信仰自检 8/8 / 风格回归计数 / 本次选用手法编号）④ 必要时附极简「民俗真实性说明（A/B/C）」⑤（可选）下游盲审交接提示。

---

## 6. 文件导航

| 路径 | 用途 |
|---|---|
| `references/corpus-intake.md` | 语料清洗、分组门槛、manifest 与逐篇观察卡协议 |
| `references/narrative-dna-framework.md` | 12 维度框架 + 中国民俗灵异 8 项专用机制 + 污染自检 |
| `references/control-corpus.md` | 对照语料差集法（分离作者签名与题材惯例） |
| `references/suspense-hooks-menu.md` | **经典 / 热门 / 创新**悬疑手法与钩子库（支持 DNA 动态推荐与多选） |
| `references/folk-authenticity.md` | A/B/C 三层证据规则与伪民俗黑名单 |
| `references/chinese-prose-craft.md` | 中文去 AI 味、反老人剧透、规则-后果接通、起名防撞音 |
| `references/originality-firewall.md` | 隔离墙高风险判定与人工 10 项复检 |
| `references/logic-self-check.md` | **出厂前 8 项逻辑、传统历法黄历与信仰自检闸门**（含联网核验协议） |
| `references/style-similarity.md` | 15 项风格量化指标解读指南 |
| `references/transfer-test.md` | 跨题材迁移测试 |
| `references/downstream-handoff.md` | 与 `short-story-integrity-reviewer` / `audio-adaptation-audit` 衔接契约 |
| `scripts/style_similarity.py` | 风格基线、manifest 生成与相似度回归（纯 Python 3） |
| `scripts/firewall_check.py` | 隔离墙 n-gram 查重、禁词/模板名扫描与精确字数（纯 Python 3） |
| `templates/*.md` | 观察卡、DNA Profile、Story Brief、Story Evaluation 模板 |

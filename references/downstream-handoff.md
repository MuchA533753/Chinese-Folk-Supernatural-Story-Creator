# 下游独立 Skill 协作契约（Handoff）

本 Skill 内置**出厂前 8 项基本逻辑、传统历法黄历与传统信仰自检闸门**（`references/logic-self-check.md`，含联网核验协议）+ 段落时间/历法/信仰锚点抽取（`scripts/firewall_check.py`），确保单用本 Skill 也不会出现前后时间、历法或传统信仰打架的硬伤。
同时，它**不替代**下游独立深度质检与交付工具——重要定稿或批量发布前，仍建议由**独立上下文**做二次盲审，避免“写完自查”的隐性脑补。

---

## 1. 移交逻辑盲审：`short-story-integrity-reviewer`

**何时移交**：成稿已通过本 Skill 的 `firewall_check.py` 与 `style_similarity.py`，准备定稿或入库前。

**推荐调用方式**：
- 若宿主支持 **Subagent**，**新开独立子代理**加载 `short-story-integrity-reviewer`（及其民俗扩展 `supernatural-extension.md`），仅把**完整故事正文**（不要把创作过程里的脑补解释带过去）交由其做 `Whole-Story-First` 盲审，卡住 `Critical = 0 → PASS` 门禁。
- 如盲审检出 `Critical / Important`：回到本 Skill 的 `REVISE` 模式做最小修复，修完后再跑隔离墙与复检。

**本 Skill 提供的对齐锚点**（已在 `templates/story-brief.md` 预留，供人工核对，盲审时勿提前喂给审查员以免剧透）：
- 核心民俗规则与触发—后果接通表
- 关键人物信息权限边界（谁何时知道什么）
- 预设伏笔与有意留白清单（区分“有意留白”与“作者忘填坑”）

---

## 2. 移交有声改编审计：`audio-adaptation-audit`

**何时移交**：如果该短篇计划做成**有声播客、有声书或多人有声剧**。

- 本 Skill 在写作期已通过 `chinese-prose-craft.md` 与 `firewall_check.py` 提前规避了明显模板名和同字撞名；
- 最终制作音频前，仍建议用 `audio-adaptation-audit` 走一遍全批跨篇专名撞音扫描、数字链密度压缩、多声部口播标记与方言门槛词注音/口头解释。

---

## 3. 移交批量交付：`story-batch-delivery`

多篇成稿均通过本 Skill 校验 + 逻辑盲审（Critical = 0）后，可直接按 `md/` 真源目录交给批量交付流程，完成 `txt / docx` 导出与在线知识库归档。

> 如果使用环境只安装了本 Skill，以上下游环节均为**完全可选**，不影响本 Skill 独立闭环使用。

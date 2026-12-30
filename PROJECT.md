# 项目说明 / Project Overview

## 项目名称 / Project Name
中国民俗灵异短篇创作 Skill / Chinese Folk Supernatural Story Creator

## 当前版本 / Current Version
`V1.0`

## 项目目标 / Purpose
将中国民俗灵异短篇的「风格提炼」与「原创创作」彻底解耦，并让「像不像」和「抄没抄」都变成可验证、可复现的工程流程：
1. 从用户故事库仅提炼可迁移的写作方法与 15 项量化风格基线；
2. 借助「经典 / 热门 / 创新」三档悬疑手法与钩子菜单扩展创作多样性；
3. 用规则与零依赖脚本双层守住素材隔离墙与民俗真实性红线；
4. 与独立逻辑盲审 / 有声审计 Skill 保持职责清晰、松耦合协作。

## V1.0 范围 / V1.0 Scope
- 渐进式披露主入口 `SKILL.md` 与 10 个模块化 `references/`。
- 语料摄入协议、逐篇 `METHOD / CONTENT` 双栏观察卡、对照语料差集与 `NEVER` 负空间。
- 结合 DNA 动态推荐的「经典 / 热门 / 创新」悬疑手法与钩子菜单（支持多选）。
- 中文民俗灵异去 AI 味工艺（反老人剧透、规则-感官后果接通、防模板名与防撞音）。
- 纯 Python 3 零依赖脚本：`style_similarity.py` 与 `firewall_check.py`。
- 下游独立质检 Skill 的可选 Handoff 契约。

## 职责边界 / Scope Boundary
- **本 Skill 负责**：风格 DNA 提炼、素材隔离、悬疑手法策划、民俗真实性、中文文风与量化风格回归。
- **不由本 Skill 替代**：独立全文逻辑闭环盲审（移交 `short-story-integrity-reviewer`）、有声播客全量听觉改编（移交 `audio-adaptation-audit`）、多格式批量交付（移交 `story-batch-delivery`）。

## 版本维护 / Version Maintenance
以根目录 `VERSION` 文件为发布版本唯一真源；每次发版同步更新 `VERSION`、`CHANGELOG.md`、`SKILL.md` frontmatter `version` 与本说明。

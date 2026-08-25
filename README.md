# 中国民俗灵异短篇创作 Skill / Chinese Folk Supernatural Story Creator

**Version / 版本：V0.1**

[中文说明](README.zh-CN.md) | [English](#english)

这是一个面向中国民俗、中国民间传统灵异题材短篇故事的 Agent Skill。它从用户提供的故事知识库中提炼可复用的叙事 DNA，并据此创作全新的故事；知识库只用于学习“怎么写”，不得直接成为新故事的具体素材。

This Agent Skill is for creating original short supernatural stories rooted in Chinese folklore and folk traditions. It extracts reusable narrative DNA from a user-supplied story collection, then uses that DNA to create a new story. The collection teaches the Skill *how to write*, never *what to reuse*.

## 核心能力 / Core capabilities

- 从故事样本提炼叙事视角、节奏、悬念、人物塑造与民俗氛围等 Narrative DNA。
- 建立素材隔离墙，禁止复用知识库中的人物、情节、地点、禁忌组合、台词或事实。
- 为原创短篇提供 Story Brief、Narrative DNA Profile 与成稿评估模板。
- 检查中国民俗语境的真实性边界，并把无法确认的内容标为文学虚构或地方传闻。

- Extract narrative DNA such as viewpoint, pacing, suspense, characterization, and folk atmosphere.
- Enforce a material-isolation firewall: names, plots, places, taboo combinations, dialogue, and facts from the source collection must not be reused.
- Provide templates for a Story Brief, Narrative DNA Profile, and final-story evaluation.
- Check authenticity boundaries for Chinese folk contexts and label unverified material as local hearsay or literary fiction.

## 项目结构 / Project layout

- `SKILL.md`：核心规则与执行流程 / Core rules and workflow
- `knowledge-base/`：用户故事样本的预留位置 / Reserved location for story samples
- `references/`：叙事 DNA、民俗真实性与原创性规则 / Narrative-DNA, authenticity, and originality guidance
- `templates/`：提炼、策划与评估模板 / Extraction, planning, and evaluation templates
- `PROJECT.md`：项目范围、版本与维护约定 / Project scope, version, and maintenance notes

## 文档 / Documentation

- [中文说明](README.zh-CN.md)
- [项目说明](PROJECT.md)
- [更新记录](CHANGELOG.md)
- [使用与版权声明](NOTICE.md)

## English

Chinese Folk Supernatural Story Creator V0.1 is a portable `SKILL.md`-based project. Read `SKILL.md` for the operating rules. The project preserves a strict separation between stylistic analysis and story material so that a newly generated story remains original.

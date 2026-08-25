# 项目说明 / Project Overview

## 项目名称 / Project name

中国民俗灵异短篇创作 Skill / Chinese Folk Supernatural Story Creator

## 当前版本 / Current version

`V0.1`

## 项目目标 / Purpose

本项目将中国民俗灵异短篇的写作分析与原创创作流程拆分为两个阶段：先从用户提供的故事知识库提炼抽象的叙事方法，再使用用户当前主题、独立研究或明确标注的文学虚构作为新故事素材。

This project separates Chinese-folk-supernatural story work into two stages: extract abstract storytelling principles from a user-provided collection, then use the user's current prompt, independent research, or clearly labelled literary fiction as the material for a new story.

## V0.1 范围 / V0.1 scope

- Narrative DNA 提炼与结构化记录。
- 中国民俗真实性边界与文学虚构标注。
- 原创性隔离与换皮复用检测。
- 故事策划、创作与成稿评估模板。

- Narrative-DNA extraction and structured recording.
- Chinese-folklore authenticity boundaries and literary-fiction labelling.
- Originality isolation and detection of superficial reskinning.
- Templates for story planning, creation, and evaluation.

## 核心约束 / Core constraints

`SKILL.md` 中的素材隔离墙是本项目的核心逻辑。V0.1 不允许将知识库中的具体人物、事件、地点、怪异设定、禁忌组合、道具、反转、台词或事实直接迁移到新故事中。

The material-isolation firewall in `SKILL.md` is the project's core logic. V0.1 does not allow concrete characters, events, places, supernatural settings, taboo combinations, props, twists, dialogue, or facts from the source collection to be transferred directly into a new story.

## 版本维护 / Version maintenance

以根目录 `VERSION` 文件作为发布版本的唯一标识；V0.1 的值固定为 `V0.1`。功能更新应同步更新 `VERSION`、`CHANGELOG.md` 与本说明。

The root `VERSION` file is the single source of truth for releases. Its V0.1 value is `V0.1`. Future feature releases should update `VERSION`, `CHANGELOG.md`, and this document together.

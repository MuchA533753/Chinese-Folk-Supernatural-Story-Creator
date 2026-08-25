# 中国民俗灵异短篇 Skill

> **当前版本：V0.1**  
> 首个公开项目版本：完成 Narrative DNA 提炼、知识库素材隔离、中国民俗真实性控制、原创故事生成与原创性复检。


## 用途

这是一个面向 **中国民俗 / 中国民间传统灵异短篇** 的 Agent Skill。

它做两件事：

1. 从你的故事知识库中提炼 **Narrative DNA**；
2. 根据 Narrative DNA 创作 **全新的故事**。

最大原则：

> **知识库只教 AI“怎么写”，不告诉 AI“写什么”。**

知识库中的人物、情节、鬼怪、地点、禁忌组合、反转、台词等默认禁止进入新故事。

## 文件结构

```text
chinese-folk-supernatural-story/
├── SKILL.md
├── README.zh-CN.md
├── knowledge-base/
│   └── README.md
├── references/
│   ├── narrative-dna-framework.md
│   ├── folk-authenticity.md
│   └── originality-firewall.md
└── templates/
    ├── narrative-dna-profile.md
    ├── story-brief.md
    └── story-evaluation.md
```

> 中文说明：
> - `SKILL.md`：Skill 的核心规则与执行流程。
> - `knowledge-base/`：后续放你的灵异短篇知识库样本。
> - `references/`：叙事 DNA、民俗真实性、原创性等分析规则。
> - `templates/`：提炼结果、故事策划与成稿评估模板。

## 推荐工作流

```text
故事知识库
   ↓
EXTRACT
   ↓
Narrative DNA Profile
   ↓
用户给新主题
   ↓
独立研究 / 原创 STORY_SOURCE
   ↓
Story Brief
   ↓
CREATE
   ↓
原创中国民俗灵异短篇
   ↓
原创性 + 民俗真实性复检
```

> 中文说明：知识库只参与 `EXTRACT` 阶段，用来提炼“怎么写”；进入 `CREATE` 后，故事素材必须来自用户的新主题、独立研究或原创设定，避免把旧故事换皮复用。

## 之后你准备知识库时

不需要先把内容重新整理成“资料卡”。

直接提供完整短篇正文更好，因为 Skill 需要观察：
- 句长与段落
- 对白密度
- 节奏
- 信息释放
- 异常升级
- 结尾余韵

如果样本来自不同风格的作者或系列，请尽量分组。

## 兼容性

核心为标准 `SKILL.md + resources/templates` 结构，可作为 Agent Skill 文件夹使用。
实际安装目录和触发方式取决于 Codex、Claude Code、Cursor 等宿主环境。

## 来源说明

设计思路参考了 `haowjy/creative-writing-skills` 中 style-creator / style-analysis
“从 prose samples 提炼可复用 voice/style principles”的方法，并针对中国民俗灵异短篇重新设计了分析框架、素材隔离、民俗真实性与原创性规则。

参考项目采用 Apache-2.0 License。本 Skill 中的中文规则与模板为重新编写内容。

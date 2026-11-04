---
name: rd-workflow
description: Use when starting or continuing a software development requirement that needs traceable analysis, OpenSpec, code review, and acceptance evidence.
---

# AI 辅助研发工作流

按同一个变更 ID 串联需求、设计、实现和验收。项目自身的 `AGENTS.md`、用户指令及现有规范优先于本技能；不得把插件默认值当作项目事实。

## 接入项目

先读项目指令、当前代码、相关文档及现有 OpenSpec。可运行插件 `scripts/probe_project.py <project-root>` 获取只读目录建议；脚本不会创建文件。若存在 `.codex/ai-rd-workflow.json`，按[项目适配](references/project-config.md)解释。缺失时从实际结构推断，冲突或不确定项交由需求方决定。用户要求在新项目启用本流程时，若尚无 OpenSpec，先检查本机 OpenSpec CLI 并按其初始化方式接入；缺少 CLI 时报告前置条件。仅在用户要求初始化时写配置，不覆盖已有 `AGENTS.md`、OpenSpec 或专题文档。

## 阶段与关口

1. **影响分析**：从当前代码入口和调用链定位模块，区分事实、推断和待确认项；覆盖业务边界、状态、权限、数据与接口、失败和回退、验收场景。使用 `assets/requirement-impact.md` 作为结构参考，保存到项目的需求目录。提交分析供需求方审阅。**未获需求方明确确认前，不编写实施规格或实现代码。**
2. **规格与技术文档**：确认后在项目现有 OpenSpec 变更目录记录 proposal、design、tasks 和适用的能力规格；用 `assets/technical-design.md` 新建或修订对应专题文档。保留旧结论的历史语境，双向链接分析、变更和技术文档。任务勾选不代表上线。
3. **隔离实现**：确认目标基线和工作区状态，按项目约定使用 Git worktree；只实现已确认范围。新增业务决策先更新分析和规格，不自行扩大范围。运行针对性验证并保留结果。
4. **独立 Review**：按[只读审查](references/review.md)由与实现者分开的 agent 检查目标基线至当前的实际差异，处理阻断问题并复核。Review 不代替需求方验收。
5. **原型与验收**：按[原型验收](references/acceptance.md)保存可本地打开的 HTML 原型和 `validation.md`，逐项对照真实实现；模拟与未验证行为必须标明。需求方验收未通过时回到实现和 Review。
6. **架构与收尾**：仅在涉及大模块或架构调整且需求方明确验收通过后更新项目指定的架构图。收尾时核对代码、OpenSpec、专题文档、原型及验证记录的状态一致。

如项目已有更严格的阶段或授权要求，以项目规则为准。不得自行签署需求确认或验收结论。

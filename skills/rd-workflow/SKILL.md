---
name: rd-workflow
description: Use when starting or continuing a software development requirement that needs traceable analysis, OpenSpec, code review, and acceptance evidence.
---

# AI 辅助研发工作流

按同一个变更 ID 串联需求、OpenSpec、测试、实现和验收。默认采用 Spec-first TDD：先把可观察行为写进 OpenSpec，再把场景映射为失败测试，最后以最小实现通过测试。项目自身的 `AGENTS.md`、用户指令及现有规范优先于本技能；不得把插件默认值当作项目事实。

## 接入项目

先读项目指令、当前代码、相关文档及现有 OpenSpec。可运行插件 `scripts/probe_project.py <project-root>` 获取只读目录建议；脚本不会创建文件。若存在 `.codex/ai-rd-workflow.json`，按[项目适配](references/project-config.md)解释。缺失时从实际结构推断，冲突或不确定项交由需求方决定。用户要求在新项目启用本流程时，若尚无 OpenSpec，先检查本机 OpenSpec CLI 并按其初始化方式接入；缺少 CLI 时报告前置条件。仅在用户要求初始化时写配置，不覆盖已有 `AGENTS.md`、OpenSpec 或专题文档。

## 阶段与关口

1. **影响分析**：从当前代码入口和调用链定位模块，区分事实、推断和待确认项；覆盖业务边界、状态、权限、数据与接口、失败和回退、验收场景。使用 `assets/requirement-impact.md` 作为结构参考，保存到项目的需求目录。提交分析供需求方审阅。**未获需求方明确确认前，不编写实施规格或实现代码。**
2. **测试就绪度**：按 `assets/test-readiness.md` 盘点测试框架、目录、稳定命令、fixture、外部依赖、CI 和已有失败。使用 `scripts/probe_project.py` 的 `testing.status` 作为提示，不把探测结果当成事实授权。
   - `bootstrap`：没有可发现的测试能力。先创建独立的测试基础设施 OpenSpec，只建立最小入口、示例测试、隔离和结果报告。
   - `legacy`：有测试但命令、目录或结果不稳定。记录失败基线，隔离或迁移高风险测试；新代码使用统一目录和命令，不要求一次性重写历史测试。
   - `ready`：有项目内测试目录、稳定命令和可重复结果。进入 Spec-first TDD。
3. **规格与技术文档**：需求确认后，在项目现有 OpenSpec 变更目录记录 `proposal.md`、`design.md`、`tasks.md`、`spec.md` 和适用的能力规格；用 `assets/technical-design.md` 新建或修订对应专题文档。每个 `SHALL` 条款或验收场景都必须在 `assets/spec-test-matrix.md` 中关联测试类型、测试文件和验收证据。若测试尚未就绪，先完成测试基础设施变更并保留旧结论的历史语境。任务勾选不代表上线。
4. **隔离实现与 TDD**：确认目标基线和工作区状态，按项目约定使用 Git worktree；只实现已确认范围。每个行为任务按 `assets/tdd-cycle.md` 执行 Red → Green → Refactor：先写一个最小失败测试，确认失败原因是功能缺失，再写让它通过的最小实现，最后在全绿后重构。新增业务决策先更新分析和规格，不自行扩大范围。配置、生成文件、一次性原型和测试基础设施配置可按模板记录例外，但不能用例外跳过业务行为测试。
5. **验证与独立 Review**：运行针对性测试、集成测试和适用的端到端验证，保存命令和结果；对 `legacy` 项目区分变更前已知失败与本次新增失败。按[只读审查](references/review.md)由与实现者分开的 agent 检查目标基线至当前的实际差异，处理阻断问题并复核。Review 不代替测试或需求方验收。
6. **原型与验收**：按[原型验收](references/acceptance.md)保存可本地打开的 HTML 原型和 `validation.md`，逐项对照真实实现；模拟与未验证行为必须标明。需求方验收未通过时回到实现和 Review。
7. **架构与收尾**：仅在涉及大模块或架构调整且需求方明确验收通过后更新项目指定的架构图。收尾时检查 `OpenSpec 场景 → TDD 测试 → 代码差异 → 测试结果 → Review → 验收记录` 的追溯链；“task 已勾选”“测试已通过”“需求方已验收”必须分别记录。

## TDD 例外与遗留测试

- Characterization test 只记录系统当前行为，不能自动成为验收规格；如果当前行为与 OpenSpec 冲突，先修订规格或创建修复变更。
- 历史测试失败时先建立基线，不得为了让测试变绿而随意修改断言；修改旧测试必须记录原因和对应的 OpenSpec 决定。
- 没有稳定测试命令时，不直接实现新的业务行为；先提交测试基础设施 OpenSpec，或者获得需求方明确的范围豁免并记录替代验证。
- 测试基础设施治理以“最小可用、可重复、可单独运行、失败可诊断”为完成条件，不以一次性重写全部测试为目标。

如项目已有更严格的阶段或授权要求，以项目规则为准。不得自行签署需求确认或验收结论。

# AI R&D Workflow

个人 Codex 插件，用于在不同项目复用需求分析、OpenSpec、测试就绪度评估、Spec-first TDD、独立 Review、HTML 原型验收和按需周报流程。

## 安装与使用

将本仓库克隆到 `~/plugins/ai-rd-workflow/`。在个人 marketplace `~/.agents/plugins/marketplace.json` 中添加指向 `./plugins/ai-rd-workflow` 的本地插件条目，然后运行 `codex plugin add ai-rd-workflow@personal`。当前开发机器已完成这一步。新开 Codex 任务后可让 Codex“用 AI 辅助研发工作流分析这个需求”或“总结上周项目工作”。

在项目根目录运行 `python3 ~/plugins/ai-rd-workflow/scripts/probe_project.py .` 可只读查看现有结构以及 `testing.status`：`bootstrap` 表示先建立测试基础设施，`legacy` 表示先记录已有失败基线，`ready` 才进入严格的 Spec-first TDD。`.codex/ai-rd-workflow.json` 是可选配置，格式见 `skills/rd-workflow/references/project-config.md`；可通过 `testDirs` 和 `testCommands` 声明测试目录与稳定测试命令。插件不自动写项目文件，项目 `AGENTS.md` 和用户指令优先。

需求分析必须由需求方确认后才能进入实现。新业务行为按 Red → Green → Refactor 执行，并在 OpenSpec 场景、测试、代码、结果和验收之间保留追溯关系。历史测试混乱时先走测试基础设施 OpenSpec，不要求一次性重写全部旧测试。重大架构图必须在需求方验收通过后更新；Review 与 HTML 原型不能代替真实验证。

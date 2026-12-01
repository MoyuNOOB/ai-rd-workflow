# 项目适配

配置文件为项目根目录的 `.codex/ai-rd-workflow.json`；这是可选的路径提示，不是执行授权。相对路径均以项目根目录为基准。配置缺失时读取项目现状，不为使用插件强制创建文件。

```json
{
  "openspecChangesDir": "openspec/changes",
  "requirementsDir": "docs/requirements",
  "technicalDocsDir": "docs/technical",
  "prototypesDir": "docs/prototypes",
  "baseBranch": "main",
  "verificationCommands": [],
  "testDirs": ["tests"],
  "testCommands": ["python -m unittest discover -s tests"],
  "architectureFiles": []
}
```

- `openspecChangesDir`：沿用项目现有变更目录，不迁移旧变更。
- `requirementsDir`、`technicalDocsDir`、`prototypesDir`：项目产物位置；可指向已有专题文档父目录。
- `baseBranch`：新需求的目标基线候选值；每次创建 worktree 前仍须核对实际分支。
- `verificationCommands`：项目既有的测试／构建命令列表；执行前仍按项目规则判断适用范围。
- `testDirs`：测试代码目录列表。未配置时探测 `tests`、`test`、`spec`；配置后只使用项目内已存在的目录。
- `testCommands`：能够在干净环境执行测试的稳定命令列表。没有测试目录或测试命令时，探测器将项目标记为 `bootstrap` 或 `legacy`，要求先建立测试基线。
- `architectureFiles`：可选架构数据与展示文件；为空表示项目没有固定架构图路径。

配置不得包含密钥。路径必须位于项目内；脚本报告的 `missing` 或 `errors` 必须处理，不能据此自动建立目录或覆盖文件。项目 `AGENTS.md` 与用户当次指令对权限、状态和业务约束拥有更高优先级。

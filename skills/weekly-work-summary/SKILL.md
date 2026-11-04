---
name: weekly-work-summary
description: Use when the user requests a weekly project work summary based on Git history and changed technical or requirement documents.
---

# 每周工作汇总

按用户指定的项目、分支和时间范围生成简洁中文业务报告。未指定周次时按用户本地时区的最近一个完整周一至周日；若存在跨时区或多分支疑问，先说明采用的口径。

1. 查看指定范围的 `git log --since=<起始> --until=<结束次日> --date=short --name-status`，再读期间变更的 OpenSpec、需求分析、技术文档、原型验证记录和必要的代码差异。必要时核对测试或发布证据；不要仅凭提交标题推断完成度。
2. 按项目实际业务主题归并，不预设行业或产品模块。区分“已交付”“进行中”“仅设计／讨论”“待核实”；提交存在、任务勾选、验收和上线是不同证据。
3. 先写业务成果与影响，再写进展和风险。把内部类名、函数名、`worker`、`refactor` 等术语转换成易懂的说法；保留必要的产品名和有来源的量化数据。
4. 证据不足时标“待核实”，不编造上线日期、使用效果或完成率。

默认格式：标题含日期范围；“本周完成”2–5 条；“进行中／风险”0–3 条；“下周关注”0–3 条；末尾列关键提交短 SHA 和文档路径。用户另有格式时遵从。此技能只生成报告，不自动创建定时任务或修改项目文档。

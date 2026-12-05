---
name: etsy-kb-query
description: "从本地Claude恢复资料、项目上下文或Obsidian知识库回答历史决策和项目状态问题，逐条给来源并保留冲突。"
---

# 本地知识查询

读取知识库/项目AGENTS，识别真实schema。按现有index、概念/实体/综合页、raw原始来源和人类笔记搜索；项目上下文使用既有registry/timeline/decision/current-work，不强制改成knowledge-base目录。

先回答本地证据支持的结论。明确区分源文件事实、用户决定、生成摘要、人类解释与助手建议；恢复业务批准顺序为用户明确决定>代码/Git>文档>助手建议。

使用文件路径、消息行/UUID、Git commit、原始链接作为定位。矛盾同时列双方，缺口写Unknown；不能把未回复当批准或放弃。外部链接只是来源信息，不在本地调查中自动访问。

只有用户要求保存时才写综合页并更新既有索引/日志；不修改人类正文或Claude原资料。引用细则见 [citation-policy.md](references/citation-policy.md)，事实可信度和业务授权可信度分开。

## 项目边界

定位项目根并读取其 AGENTS.md 和 CODEX_MASTER_INSTRUCTION.md（若存在）；技能仅提供工作流，不授予额外权限。用户明确决定优先于历史建议。确认当前源码、开发/运行副本和未提交修改；不整目录覆盖，不自动安装依赖、调用子代理或启动MCP。生产发布、生产数据/账号/支付/密钥及活跃worker替换按当前项目授权处理。

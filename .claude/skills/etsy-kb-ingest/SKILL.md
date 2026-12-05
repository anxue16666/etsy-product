---
name: etsy-kb-ingest
description: "把本地历史对话、项目文档或业务资料转成有原始定位的知识记录，保留决定状态且不覆盖来源。"
---

# 本地资料入库

每次一个来源，先读schema和原资料。记录来源类型、完整定位、时间、作者或Git branch/commit；来自恢复对话时记录conversation/message UUID和完整性。

按 [source-record-template.md](references/source-record-template.md) 写Summary、Key Takeaways、Keywords and Concepts、Important Details、Open Questions、Links Into Wiki；引用原始位置，缺失不补写。

PDF/Git资料参考相应本地指南，限定为用户授权的本地资料。联网需要独立符合当前请求；迁移本身不授予联网权限。保留旧源文件，不搬迁或覆盖。

区分Idea/Considered/Decided/Started/Blocked/Abandoned/Completed/Replaced/Unknown。以实际代码/Git核验交付；不把建议变成待办批准，不把没有回复记为放弃。

写入用户指定资料目录，再更新现有索引/日志。争议登记review，不改写人类笔记。相同来源/正文hash识别重复；保留版本和出处。

## 项目边界

定位项目根并读取其 AGENTS.md 和 CODEX_MASTER_INSTRUCTION.md（若存在）；技能仅提供工作流，不授予额外权限。用户明确决定优先于历史建议。确认当前源码、开发/运行副本和未提交修改；不整目录覆盖，不自动安装依赖、调用子代理或启动MCP。生产发布、生产数据/账号/支付/密钥及活跃worker替换按当前项目授权处理。

# Twitter/X 宣传稿

我做了一个新的 Codex 插件 MVP：Prompt Git。

它把 Prompt 当成真正的工程资产来管理，而不是散落在聊天记录里的临时文本：

- Prompt 以 Markdown 文件沉淀在本地仓库
- Codex Skill 根据工程/产品任务自动路由模板
- 执行前先预览 Prompt 和计划摘要
- 用户修改 Prompt 后只生成 diff 建议，不自动覆盖原资产
- 全流程本地运行，适合团队审查、版本控制和逐步扩展

首版内置工程和产品两类场景，覆盖代码审查、调试分析、PRD 拆解和路线图规划。

我喜欢这个方向的一点是：它不是追求“更神奇的 Prompt”，而是让 Prompt 进入可复用、可审阅、可治理的工作流。

GitHub: https://github.com/d8dzmf5mfn/prompt-git

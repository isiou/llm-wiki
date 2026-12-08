# AI Agent 的 Memory 记忆系统设计

无记忆的 Agent 每次对话都像“失忆”，无法记住用户偏好、历史决策或跨会话任务进展。完整的 Agent Memory 通常分为短期记忆与长期记忆两类：

1. **短期记忆（Short-term / Working Memory）**：
   - 聚焦当前会话或单次任务执行过程中的上下文窗口内容、中间推理步骤与工具调用结果。
   - 在 LangGraph 中常通过线程级 State + Checkpointer 实现，同时需要配合上下文压缩、滑动窗口或摘要机制防止超出 Context Window 上限。

2. **长期记忆（Long-term Memory）**：
   - 跨会话持久保存的知识与状态，常见分为三层：
     - **情景记忆（Episodic Memory）**：记录过往交互事件、任务执行轨迹与经验教训。
     - **语义记忆（Semantic Memory）**：沉淀稳定事实、领域概念与结构化知识（如向量库或 Markdown 知识库）。
     - **程序记忆（Procedural Memory）**：保存可复用的工作流规则、偏好配置或工具使用习惯。

有效的 Memory 架构需要解决“何时写入、如何去重合并、何时遗忘/过期以及如何低延迟检索”四个核心问题。

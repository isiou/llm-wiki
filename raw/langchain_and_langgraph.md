# LangChain 与 LangGraph 架构演进笔记

在构建 AI Agent 的早期阶段，LangChain 提供了链式编排（LCEL）与基础 AgentExecutor，适合处理线性或预设步骤的任务。但在生产环境中，复杂的 Agent 往往需要循环试错、状态分支、人工审批（Human-in-the-Loop）以及长时间运行后的断点恢复，传统 DAG 难以胜任。

LangGraph 将工作流建模为有向循环图（Cyclic State Graph），核心由三部分组成：

- **State（状态）**：在节点间传递和归约（Reducer）的共享数据结构，通常结合 Checkpointer 持久化到内存、SQLite 或 PostgreSQL。
- **Node（节点）**：执行具体逻辑的函数或子图，例如调用大模型、执行 Tool Calling、触发检索或等待人工确认。
- **Edge（边）**：控制流转路径，支持固定边与条件边（Conditional Edges），实现“规划 -> 执行 -> 反思 -> 重试”的闭环。

与纯提示词驱动的 Agent 相比，LangGraph 的优势在于状态可观测、可回放（Time Travel）以及与持久化记忆系统的天然契合。

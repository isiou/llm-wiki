---
sources:
  langchain_and_langgraph.md: 6ef17a6ebf43d158a2e7607f6b004a4dfccddcbcf50942cc83dd9a9a942dcf86
---

# LangGraph

## 概述

LangGraph 将 Agent 工作流建模为有向循环图（Cyclic State Graph），以支持循环试错、状态分支、人工审批与断点恢复（来源：langchain_and_langgraph.md）。

## 核心要点

- **State（状态）**：在节点间传递并归约（Reducer）的共享数据结构，通常结合 Checkpointer 持久化到内存、SQLite 或 PostgreSQL（来源：langchain_and_langgraph.md）。
- **Node（节点）**：执行具体逻辑的函数或子图，例如调用大模型、执行 Tool Calling、触发检索或等待人工确认（来源：langchain_and_langgraph.md）。
- **Edge（边）**：控制流转路径，支持固定边与条件边（Conditional Edges），实现“规划 -> 执行 -> 反思 -> 重试”的闭环（来源：langchain_and_langgraph.md）。
- 与纯提示词驱动的 Agent 相比，LangGraph 具备状态可观测、可回放（Time Travel）以及与持久化记忆系统天然契合的优势（来源：langchain_and_langgraph.md）。
- 其持久化与状态管理能力可与 [[Agent 记忆系统]]、[[短期记忆]]、[[长期记忆]] 及 [[记忆生命周期管理]] 等机制结合，支撑长期运行任务（来源：langchain_and_langgraph.md）。

## 关联词条

- [[LangChain]]
- [[有向循环图（Cyclic State Graph）]]
- [[Agent 记忆系统]]
- [[短期记忆]]
- [[长期记忆]]
- [[记忆生命周期管理]]
- [[检索增强生成（RAG）]]

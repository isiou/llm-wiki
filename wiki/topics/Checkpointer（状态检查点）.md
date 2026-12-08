---
sources:
  langchain_and_langgraph.md: 6ef17a6ebf43d158a2e7607f6b004a4dfccddcbcf50942cc83dd9a9a942dcf86
---

# Checkpointer（状态检查点）

## 概述

Checkpointer 是 [[LangGraph]] 中负责持久化工作流状态的机制：将 [[有向循环图（Cyclic State Graph）]] 的共享 State 按会话或线程写入内存、SQLite 或 PostgreSQL，使 Agent 能够在中断后从断点继续运行（来源：langchain_and_langgraph.md）。

## 核心要点

- **持久化对象是 State**：State 是在节点之间传递并按 Reducer 归约的共享数据结构，Checkpointer 保存的是它在各执行步上的快照（来源：langchain_and_langgraph.md）。
- **三种存储后端**：内存便于开发调试、SQLite 适合轻量本地运行、PostgreSQL 面向生产多实例与并发场景，按部署形态选型（来源：langchain_and_langgraph.md）。
- **支撑三项上层能力**：长时间运行任务的中断恢复、[[Human-in-the-Loop（人工介入）]] 的暂停与继续、以及时间旅行回放与历史分支对比（来源：langchain_and_langgraph.md）。
- **与记忆系统的分工**：Checkpointer 承载单次任务运行态，近似 [[短期记忆]] 的持久化载体；跨会话沉淀的事实与经验仍由 [[长期记忆]] 负责（来源：langchain_and_langgraph.md）。
- **工程价值**：状态可观测、可回放，使 Agent 的调试从"看日志猜过程"转为"按步重放现场"（来源：langchain_and_langgraph.md）。

## 关联词条

- [[LangGraph]]
- [[有向循环图（Cyclic State Graph）]]
- [[Human-in-the-Loop（人工介入）]]
- [[短期记忆]]
- [[长期记忆]]

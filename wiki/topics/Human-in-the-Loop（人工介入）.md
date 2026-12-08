---
sources:
  langchain_and_langgraph.md: 6ef17a6ebf43d158a2e7607f6b004a4dfccddcbcf50942cc83dd9a9a942dcf86
---

# Human-in-the-Loop（人工介入）

## 概述

Human-in-the-Loop 指在 Agent 工作流的特定节点主动中断自动执行，交由人工确认、修改或否决后再继续流转的机制。它是 [[LangGraph]] 相对早期链式编排的关键增益点，用于高风险操作审批与低置信度结果校正（来源：langchain_and_langgraph.md）。

## 核心要点

- **实现前提是可暂停的状态**：必须先把当前 State 持久化，恢复时从断点继续，而非从头重跑，因此强依赖 [[Checkpointer（状态检查点）]] 落盘现场（来源：langchain_and_langgraph.md）。
- **在图结构中的位置**：通常以专用的"等待确认"节点配合条件边实现，人工反馈作为分支条件决定下一步走向（来源：langchain_and_langgraph.md）。
- **典型触发场景**：发起写操作、支付或任何带外部副作用的动作前审批；检索与推理结果置信度不足时人工补充或纠偏（来源：langchain_and_langgraph.md）。
- **表达能力对比**：纯 DAG 与 [[LCEL（LangChain Expression Language）]] 链无法在运行中途插入外部等待，这是生产型 Agent 迁移到图编排的主要动因之一（来源：langchain_and_langgraph.md）。
- **与回放能力互补**：配合时间旅行可回到人工介入前的任一状态重新决策，便于复盘与分支对比（来源：langchain_and_langgraph.md）。

## 关联词条

- [[LangGraph]]
- [[有向循环图（Cyclic State Graph）]]
- [[Checkpointer（状态检查点）]]
- [[LCEL（LangChain Expression Language）]]

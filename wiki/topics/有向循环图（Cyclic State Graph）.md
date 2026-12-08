---
sources:
  langchain_and_langgraph.md: 6ef17a6ebf43d158a2e7607f6b004a4dfccddcbcf50942cc83dd9a9a942dcf86
---

# 有向循环图（Cyclic State Graph）

## 概述

有向循环图（Cyclic State Graph）是一种允许工作流在节点之间循环流转的图结构，用于建模需要反复规划、执行、反思与重试的复杂 Agent 流程（来源：langchain_and_langgraph.md）。

## 核心要点

- 由 **State（状态）**、**Node（节点）** 与 **Edge（边）** 三部分构成：状态在节点间传递和归约，节点执行具体逻辑，边控制流转路径（来源：langchain_and_langgraph.md）。
- 支持固定边与条件边（Conditional Edges），从而表达状态分支、循环试错与“规划 -> 执行 -> 反思 -> 重试”的闭环（来源：langchain_and_langgraph.md）。
- 相比传统 DAG，更适用于需要人工审批（Human-in-the-Loop）和长时间运行后断点恢复的生产级 Agent 场景（来源：langchain_and_langgraph.md）。
- 与 Checkpointer 持久化机制结合后，可实现状态可观测与可回放（Time Travel），并与持久化记忆系统天然契合（来源：langchain_and_langgraph.md）。
- [[LangGraph]] 是将该图结构落地为 Agent 编排框架的代表性实现；[[LangChain]] 的线性链式编排则提供了对照基线（来源：langchain_and_langgraph.md）。

## 关联词条

- [[LangGraph]]
- [[LangChain]]
- [[Agent 记忆系统]]
- [[长期记忆]]

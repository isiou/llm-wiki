---
sources:
  langchain_and_langgraph.md: 6ef17a6ebf43d158a2e7607f6b004a4dfccddcbcf50942cc83dd9a9a942dcf86
---

# LangChain

## 概述

LangChain 是早期构建 AI Agent 的编排框架，提供链式编排（LCEL）与基础 AgentExecutor，适合处理线性或预设步骤的任务（来源：langchain_and_langgraph.md）。

## 核心要点

- 通过 LCEL 进行链式编排，将多个处理步骤串联为可组合流程（来源：langchain_and_langgraph.md）。
- 提供基础 AgentExecutor，面向线性或预设步骤的 Agent 任务（来源：langchain_and_langgraph.md）。
- 在生产环境中，复杂 Agent 往往需要循环试错、状态分支、人工审批（Human-in-the-Loop）以及长时间运行后的断点恢复，传统 DAG 式编排难以胜任（来源：langchain_and_langgraph.md）。
- 其编排能力为后续采用 [[有向循环图（Cyclic State Graph）]] 的 [[LangGraph]] 演进提供了背景与对比基线（来源：langchain_and_langgraph.md）。

## 关联词条

- [[LangGraph]]
- [[有向循环图（Cyclic State Graph）]]
- [[Agent 记忆系统]]

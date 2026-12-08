---
sources:
  advanced_and_agentic_rag.md: 58d2d0f8235a0e24b7c1336551a42b456be19c02333b2d0dd6a2763c88b494d2
---

# Agentic RAG

## 概述

Agentic RAG 把检索从“固定前置步骤”升级为“Agent 可自主决策的工具与循环动作”（来源：advanced_and_agentic_rag.md）。它不再假设一次 Top-K 检索足以支撑生成，而是让 Agent 在检索后评估证据是否充分，并根据不足情况决定下一步动作（来源：advanced_and_agentic_rag.md）。这一范式可建立在 [[进阶 RAG]] 的检索优化能力之上，并与 [[检索增强生成（RAG）]] 的基础流程形成演进关系（来源：advanced_and_agentic_rag.md）。

## 核心要点

- **证据评估与循环**：Agent 可以先检索一次并评估结果是否充分；若证据不足，则进入下一轮检索或处理（来源：advanced_and_agentic_rag.md）。
- **自主决策动作**：证据不足时，Agent 可拆解子问题、更换关键词，或调用 [[MCP（Model Context Protocol）]] 暴露的外部知识库工具再次检索（来源：advanced_and_agentic_rag.md）。
- **多轮编排与纠错**：可结合 [[LangGraph]] 实现多轮检索与自我纠错，使检索过程具备规划、迭代与反馈能力（来源：advanced_and_agentic_rag.md）。
- **与进阶 RAG 的区别**：进阶 RAG 主要优化固定流水线中的检索前、检索中、检索后组件；Agentic RAG 则将检索本身转化为可规划、可迭代的 Agent 行为（来源：advanced_and_agentic_rag.md）。

## 关联词条

- [[进阶 RAG]]
- [[检索增强生成（RAG）]]
- [[LLM Wiki]]
- [[Wiki 索引]]

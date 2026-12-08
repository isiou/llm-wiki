---
sources:
  langchain_and_langgraph.md: 6ef17a6ebf43d158a2e7607f6b004a4dfccddcbcf50942cc83dd9a9a942dcf86
---

# LCEL（LangChain Expression Language）

## 概述

LCEL 是 [[LangChain]] 早期提供的链式编排语言，以组件组合的方式把提示词模板、大模型、输出解析器、检索器等构件串联为一条可执行链条，主要用于构建线性或步骤预设的任务流水线（来源：langchain_and_langgraph.md）。

## 核心要点

- **声明式组合**：通过统一的可组合接口将多个组件按顺序串接，形成从输入到输出的确定性链路，降低胶水代码量（来源：langchain_and_langgraph.md）。
- **面向线性流程**：适合"提示词 → 模型 → 解析"这类步骤固定的任务，流程在编写时即已确定，运行时不做动态路径选择（来源：langchain_and_langgraph.md）。
- **表达力边界**：原生不具备循环试错、条件分支、状态持久化与断点恢复能力，复杂 Agent 只能退化为多层嵌套或交由上层运行时处理（来源：langchain_and_langgraph.md）。
- **与图编排的分野**：LCEL 描述的是一条链（Chain），[[有向循环图（Cyclic State Graph）]] 描述的是一张带环的图（Graph）；前者适合预设步骤，后者支撑"规划 → 执行 → 反思 → 重试"的闭环（来源：langchain_and_langgraph.md）。
- **生产环境缺口**：当任务需要人工审批（Human-in-the-Loop）、长时间运行后恢复现场时，链式编排难以胜任，这是向 [[LangGraph]] 演进的直接动因（来源：langchain_and_langgraph.md）。

## 关联词条

- [[LangChain]]
- [[AgentExecutor]]
- [[LangGraph]]
- [[有向循环图（Cyclic State Graph）]]

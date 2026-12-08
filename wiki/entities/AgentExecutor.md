---
sources:
  langchain_and_langgraph.md: 6ef17a6ebf43d158a2e7607f6b004a4dfccddcbcf50942cc83dd9a9a942dcf86
---

# AgentExecutor

## 概述

AgentExecutor 是 [[LangChain]] 提供的基础 Agent 执行器，负责承载"由大模型决定调用哪个工具、宿主执行工具、结果回填后再推理"的循环，直至模型给出最终回答。它适合工具数量有限、流程相对简单的任务（来源：langchain_and_langgraph.md）。

## 核心要点

- **内置对话式循环**：按"思考 → 行动 → 观察"反复迭代，每一步调用都依赖 [[Tool 与 Function Calling]] 输出的结构化参数（来源：langchain_and_langgraph.md）。
- **职责边界清晰**：模型只负责决策，真正的工具执行与结果回传由宿主应用完成，执行器负责串联这一过程（来源：langchain_and_langgraph.md）。
- **可观测性不足**：循环内部状态对开发者不透明，中间步骤难以单独回放、审查或注入人工干预（来源：langchain_and_langgraph.md）。
- **控制粒度较粗**：缺少细粒度条件分支、并行汇合、超时与重试的显式建模，出错时通常只能整体重跑（来源：langchain_and_langgraph.md）。
- **演进基线**：正是 AgentExecutor 在线性编排上的局限，推动 [[LangGraph]] 以 State / Node / Edge 显式建模工作流，实现状态可观测与可回放（来源：langchain_and_langgraph.md）。

## 关联词条

- [[LangChain]]
- [[Tool 与 Function Calling]]
- [[LangGraph]]
- [[LCEL（LangChain Expression Language）]]

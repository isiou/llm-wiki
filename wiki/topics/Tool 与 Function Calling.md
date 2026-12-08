---
sources:
  mcp_and_tool_calling.md: 4d7235b028dfdf6b453b1aa708f8fb474e6652421f8d4f7d5dec246438b17289
---

# Tool 与 Function Calling

## 概述

Tool / Function Calling 是大模型与外部世界交互的基础能力：模型根据工具的 JSON Schema 定义决定是否调用某个函数，并输出结构化参数，由宿主应用执行后将结果回传给模型。（来源：mcp_and_tool_calling.md）

## 核心要点

- 调用决策与参数生成由模型完成，实际执行由宿主应用负责，形成“模型决策—应用执行—结果回传”的闭环。（来源：mcp_and_tool_calling.md）
- 工具通过 JSON Schema 描述能力与参数结构，使模型能够进行结构化调用并受参数约束。（来源：mcp_and_tool_calling.md）
- 在 Agent 架构中，Function Calling 或编排框架负责在对话循环中调度工具；例如 [[LangGraph]] 可用有向循环图组织多步工具调用与状态流转。（来源：mcp_and_tool_calling.md）
- 当工具数量增多且需要跨客户端复用时，把所有工具硬编码进单个应用会导致 IDE、桌面助手、自研 Agent 等重复对接，需要标准化接入层，参见 [[MCP（Model Context Protocol）]]。（来源：mcp_and_tool_calling.md）

## 关联词条

- [[MCP（Model Context Protocol）]]
- [[MCP Server]]
- [[LangGraph]]

---
sources:
  mcp_and_tool_calling.md: 4d7235b028dfdf6b453b1aa708f8fb474e6652421f8d4f7d5dec246438b17289
---

# MCP Server

## 概述

MCP Server 是 MCP 架构中向外暴露能力的服务端组件，负责向 MCP Host / Client 提供 Tools、Resources 与 Prompts 三类核心能力。（来源：mcp_and_tool_calling.md）

## 核心要点

- Tools：可执行动作，能力上类似 [[Tool 与 Function Calling]]，供模型在对话循环中按需调用。（来源：mcp_and_tool_calling.md）
- Resources：只读上下文与数据，供客户端读取并注入模型上下文。（来源：mcp_and_tool_calling.md）
- Prompts：可复用提示词模板，便于跨客户端统一提示策略。（来源：mcp_and_tool_calling.md）
- 可通过 stdio 本地进程通信或 Streamable HTTP 等远程流式传输接入，从而隔离权限并统一管理外部工具。（来源：mcp_and_tool_calling.md）

## 关联词条

- [[MCP（Model Context Protocol）]]
- [[Tool 与 Function Calling]]
- [[LangGraph]]

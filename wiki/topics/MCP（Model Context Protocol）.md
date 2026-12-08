---
sources:
  mcp_and_tool_calling.md: 4d7235b028dfdf6b453b1aa708f8fb474e6652421f8d4f7d5dec246438b17289
---

# MCP（Model Context Protocol）

## 概述

MCP 是面向 AI 客户端的标准化客户端-服务端连接协议，用于将工具与资源接入从单应用硬编码中解耦，使不同 AI 客户端能够复用同一组数据源与工具服务。（来源：mcp_and_tool_calling.md）

## 核心要点

- MCP Host / Client 承载模型与对话流程，负责发现并连接 MCP Server；[[MCP Server]] 向外暴露 Tools、Resources、Prompts 三类核心能力。（来源：mcp_and_tool_calling.md）
- Tools 是可执行动作，能力上类似 [[Tool 与 Function Calling]]；Resources 提供只读上下文与数据；Prompts 提供可复用提示词模板。（来源：mcp_and_tool_calling.md）
- 传输机制支持本地进程通信（stdio）与远程流式传输（如 Streamable HTTP），便于安全隔离权限并统一管理外部工具。（来源：mcp_and_tool_calling.md）
- 在 Agent 架构中，MCP 负责标准化“工具与资源的接入层”，而 [[Tool 与 Function Calling]] 或编排框架（如 [[LangGraph]]）负责在对话循环中调度这些工具。（来源：mcp_and_tool_calling.md）

## 关联词条

- [[Tool 与 Function Calling]]
- [[MCP Server]]
- [[LangGraph]]

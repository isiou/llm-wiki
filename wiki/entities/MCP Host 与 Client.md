---
sources:
  mcp_and_tool_calling.md: 4d7235b028dfdf6b453b1aa708f8fb474e6652421f8d4f7d5dec246438b17289
---

# MCP Host 与 Client

## 概述

MCP Host / Client 是 [[MCP（Model Context Protocol）]] 架构中的应用侧角色：它承载模型与对话流程（如 Agent 运行时或编辑器），并负责发现并连接 [[MCP Server]]。在工具数量增多、跨客户端复用需求上升的背景下，这一层的存在使 IDE、桌面助手、自研 Agent 等不同客户端不必各自重复对接同一批数据源与工具服务（来源：mcp_and_tool_calling.md）。

## 核心要点

- **定位**：承载模型与对话流程的应用，例如 Agent 运行时或代码编辑器；客户端组件则承担与 Server 建立连接的实际职责（来源：mcp_and_tool_calling.md）。
- **核心职责**：发现并连接 MCP Server，从 Server 侧获取 Tools、Resources、Prompts 三类能力，供模型在对话中使用（来源：mcp_and_tool_calling.md）。
- **解决的痛点**：在缺少标准化接入层时，各 AI 客户端需要把工具硬编码进单个应用，导致同一数据源与工具服务被反复对接；Host/Client 层把这种对接收敛为协议层的一次实现（来源：mcp_and_tool_calling.md）。
- **与调度层的边界**：Host/Client 只负责“接入”，模型是否调用、如何调用工具仍由 [[Tool 与 Function Calling]] 的决策机制与 [[LangGraph]] 等编排框架执行（来源：mcp_and_tool_calling.md）。
- **部署形态**：可运行在本地进程中，也可作为远程客户端连接远端 Server，具体取决于所选 [[MCP 传输机制]]（来源：mcp_and_tool_calling.md）。

## 关联词条

- [[MCP（Model Context Protocol）]]
- [[MCP Server]]
- [[MCP 传输机制]]
- [[工具接入层与工具调度层]]
- [[Tool 与 Function Calling]]
- [[LangGraph]]

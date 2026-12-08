---
sources:
  mcp_and_tool_calling.md: 4d7235b028dfdf6b453b1aa708f8fb474e6652421f8d4f7d5dec246438b17289
---

# MCP 传输机制

## 概述

MCP 传输机制指 [[MCP Host 与 Client]] 与 [[MCP Server]] 之间建立连接、传递请求与结果的方式。协议支持本地进程通信（stdio）与远程流式传输（如 Streamable HTTP）两类形态，其设计目标之一是便于安全隔离权限与统一管理外部工具（来源：mcp_and_tool_calling.md）。

## 核心要点

- **本地进程通信（stdio）**：客户端与 Server 以本地进程形式通信，Server 与宿主应用处于同一机器环境，适合本地工具与文件的直接接入（来源：mcp_and_tool_calling.md）。
- **远程流式传输（Streamable HTTP）**：面向远端 Server 的流式连接方式，使多个客户端可共享同一工具与数据服务（来源：mcp_and_tool_calling.md）。
- **权限隔离价值**：通过把工具服务放到独立的 Server 进程中并以协议通信，可对工具的执行权限做隔离，而不必将全部能力直接嵌入客户端应用（来源：mcp_and_tool_calling.md）。
- **统一管理价值**：工具与资源的注册、更新集中在 Server 侧，客户端只需按协议发现与连接，避免在各客户端分别硬编码（来源：mcp_and_tool_calling.md）。
- **选型含义**：本地场景优先 stdio 以减少网络与鉴权成本；需要跨机器、跨客户端复用时选择远程流式传输（来源：mcp_and_tool_calling.md）。

## 关联词条

- [[MCP（Model Context Protocol）]]
- [[MCP Host 与 Client]]
- [[MCP Server]]
- [[工具接入层与工具调度层]]

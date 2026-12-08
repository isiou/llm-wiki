# Tool / Function Calling 与 MCP（Model Context Protocol）

Tool / Function Calling 是大模型与外部世界交互的基础能力：模型根据工具的 JSON Schema 定义决定是否调用某个函数，并输出结构化参数，由宿主应用执行后将结果回传给模型。

随着工具数量增多以及跨客户端复用需求上升，直接把所有工具硬编码进单个应用的痛点显现：不同 AI 客户端（IDE、桌面助手、自研 Agent）需要重复对接数据源与工具服务。

MCP（Model Context Protocol）提出了一种标准化的客户端-服务端连接协议：

- **MCP Host / Client**：承载模型与对话流程的应用（如 Agent 运行时或编辑器），负责发现并连接 MCP Server。
- **MCP Server**：向外暴露三类核心能力：Tools（可执行动作，类似 Function Calling）、Resources（只读上下文与数据）以及 Prompts（可复用提示词模板）。
- **传输机制**：支持本地进程通信（stdio）与远程流式传输（如 Streamable HTTP），便于安全隔离权限与统一管理外部工具。

在实际 Agent 架构中，MCP 负责标准化“工具与资源的接入层”，而 Function Calling 或编排框架（如 LangGraph）负责在对话循环中调度这些工具。

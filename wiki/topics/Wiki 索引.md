---
sources:
  advanced_and_agentic_rag.md: 58d2d0f8235a0e24b7c1336551a42b456be19c02333b2d0dd6a2763c88b494d2
  rag_vs_wiki.md: 9565a3d210716080a1484847af649e53772e1438ecf2943b92f9612c3c1e44c1
---

# Wiki 索引

## 概述

本页为知识库总索引，对应路径 `wiki/index.md`；条目内容均源自本次原始资料（来源：rag_vs_wiki.md）。

## 核心要点

- [[检索增强生成（RAG）]]（`wiki/rag.md`）：传统 RAG 在每次提问时动态检索原始切片，接入快但跨文档关联弱、需重复理解碎片（来源：rag_vs_wiki.md）。
- [[LLM Wiki]]（`wiki/llm-wiki.md`）：将原始资料一次性或增量编译为结构化 Markdown 页面，提前建立概念链接与汇总索引，使后续问答更连贯、可追溯（来源：rag_vs_wiki.md）。

## 关联词条

- [[检索增强生成（RAG）]]
- [[LLM Wiki]]

---

### 补充更新（来自 advanced_and_agentic_rag.md）

# Wiki 索引

## 概述

本页为知识库总索引，对应 `wiki/index.md`，用于列出全部词条路径与一句话摘要；本次编译新增 [[进阶 RAG]] 与 [[Agentic RAG]] 两个词条（来源：advanced_and_agentic_rag.md）。索引维护遵循 [[LLM Wiki]] 的汇总与双链组织方式（来源：wiki/index.md）。

## 核心要点

- [LLM Wiki](topics/LLM Wiki.md)：将原始资料一次性或增量编译为结构化 Markdown 页面，提前建立概念链接与汇总索引。（来源：wiki/index.md）
- [Wiki 索引](topics/Wiki 索引.md)：知识库总索引（wiki/index.md），列出全部词条路径与一句话摘要。（来源：wiki/index.md）
- [检索增强生成（RAG）](topics/检索增强生成（RAG）.md)：传统 RAG 在每次提问时动态检索原始切片，接入快但跨文档关联弱、需重复理解碎片。（来源：wiki/index.md）
- [进阶 RAG](topics/进阶 RAG.md)：在传统 RAG 流水线基础上，通过检索前、检索中、检索后三阶段优化提升召回、精排与上下文质量。（来源：advanced_and_agentic_rag.md）
- [Agentic RAG](topics/Agentic RAG.md)：将检索升级为 Agent 可自主决策的工具与循环动作，支持证据评估、问题拆解、换词检索、外部工具调用与多轮纠错。（来源：advanced_and_agentic_rag.md）

## 关联词条

- [[LLM Wiki]]
- [[检索增强生成（RAG）]]
- [[进阶 RAG]]
- [[Agentic RAG]]

---

### 补充更新（来自 langchain_and_langgraph.md）

# Wiki 索引

## 概述

本页为 LLM Wiki 总索引（wiki/index.md），汇总当前全部词条路径与一句话摘要，便于按主题快速定位与交叉阅读。

## 核心要点

- [Agent 记忆系统](topics/Agent 记忆系统.md)：为 Agent 提供跨轮次、跨会话状态保持的短期与长期记忆架构，解决无记忆导致的用户偏好与任务进展丢失问题。
- [Agentic RAG](topics/Agentic RAG.md)：将检索升级为 Agent 可自主决策的工具与循环动作，支持证据评估、问题拆解、换词检索、外部工具调用与多轮纠错。
- [LLM Wiki](topics/LLM Wiki.md)：将原始资料一次性或增量编译为结构化 Markdown 页面，提前建立概念链接与汇总索引。
- [LangChain](topics/LangChain.md)：早期 Agent 编排框架，提供 LCEL 链式编排与基础 AgentExecutor，适合线性或预设步骤任务。
- [LangGraph](topics/LangGraph.md)：以有向循环图建模 Agent 工作流，支持状态、条件边、持久化与断点恢复。
- [Wiki 索引](topics/Wiki 索引.md)：知识库总索引（wiki/index.md），列出全部词条路径与一句话摘要，并已纳入 LangChain、LangGraph 与有向循环图等词条。
- [有向循环图（Cyclic State Graph）](topics/有向循环图（Cyclic State Graph）.md)：以 State、Node、Edge 构成可循环工作流，支持分支、重试和人工介入。
- [检索增强生成（RAG）](topics/检索增强生成（RAG）.md)：传统 RAG 在每次提问时动态检索原始切片，接入快但跨文档关联弱、需重复理解碎片。
- [短期记忆](topics/短期记忆.md)：Agent 在当前会话或单次任务中的工作记忆，承载上下文窗口、推理步骤与工具结果，并需压缩以防溢出。
- [记忆生命周期管理](topics/记忆生命周期管理.md)：围绕记忆的写入时机、去重合并、遗忘过期与低延迟检索四个核心问题的治理机制。
- [进阶 RAG](topics/进阶 RAG.md)：在传统 RAG 流水线基础上，通过检索前、检索中、检索后三阶段优化提升召回、精排与上下文质量。
- [长期记忆](topics/长期记忆.md)：Agent 跨会话持久保存的知识与状态，包含情景记忆、语义记忆与程序记忆三层。

## 关联词条

- [[LLM Wiki]]
- [[LangChain]]
- [[LangGraph]]
- [[有向循环图（Cyclic State Graph）]]

---

### 补充更新（来自 mcp_and_tool_calling.md）

# Wiki 索引

## 概述

LLM Wiki 总索引，列出全部词条路径与一句话摘要，并已纳入 MCP 与工具调用相关词条。

## 核心要点

- [Agent 记忆系统](topics/Agent 记忆系统.md)：为 Agent 提供跨轮次、跨会话状态保持的短期与长期记忆架构，解决无记忆导致的用户偏好与任务进展丢失问题。
- [Agentic RAG](topics/Agentic RAG.md)：将检索升级为 Agent 可自主决策的工具与循环动作，支持证据评估、问题拆解、换词检索、外部工具调用与多轮纠错。
- [LLM Wiki](topics/LLM Wiki.md)：将原始资料一次性或增量编译为结构化 Markdown 页面，提前建立概念链接与汇总索引。
- [LangChain](entities/LangChain.md)：早期 AI Agent 编排框架，提供 LCEL 链式编排与基础 AgentExecutor，适合线性或预设步骤任务。
- [LangGraph](entities/LangGraph.md)：以有向循环图建模 Agent 工作流，支持状态、条件边、持久化与断点恢复。
- [MCP（Model Context Protocol）](topics/MCP（Model Context Protocol）.md)：面向 AI 客户端的标准化客户端-服务端连接协议，将工具与资源接入从单应用硬编码中解耦。
- [MCP Server](entities/MCP Server.md)：MCP 架构中暴露 Tools、Resources、Prompts 三类能力的服务端组件。
- [Tool 与 Function Calling](topics/Tool 与 Function Calling.md)：大模型依据 JSON Schema 决定调用工具并输出结构化参数，由宿主应用执行并回传结果的基础能力。
- [Wiki 索引](topics/Wiki 索引.md)：知识库总索引，列出全部词条路径与一句话摘要，并已纳入 MCP 与工具调用相关词条。
- [有向循环图（Cyclic State Graph）](topics/有向循环图（Cyclic State Graph）.md)：以 State、Node、Edge 构成可循环工作流，支持分支、重试和人工介入。
- [检索增强生成（RAG）](topics/检索增强生成（RAG）.md)：传统 RAG 在每次提问时动态检索原始切片，接入快但跨文档关联弱、需重复理解碎片。
- [短期记忆](topics/短期记忆.md)：Agent 在当前会话或单次任务中的工作记忆，承载上下文窗口、推理步骤与工具结果，并需压缩以防溢出。
- [记忆生命周期管理](topics/记忆生命周期管理.md)：围绕记忆的写入时机、去重合并、遗忘过期与低延迟检索四个核心问题的治理机制。
- [进阶 RAG](topics/进阶 RAG.md)：在传统 RAG 流水线基础上，通过检索前、检索中、检索后三阶段优化提升召回、精排与上下文质量。
- [长期记忆](topics/长期记忆.md)：Agent 跨会话持久保存的知识与状态，包含情景记忆、语义记忆与程序记忆三层。

## 关联词条

- [[LLM Wiki]]
- [[MCP（Model Context Protocol）]]
- [[Tool 与 Function Calling]]

---

### 补充更新（来自 rag_vs_wiki.md）

# Wiki 索引

## 概述

知识库总索引，列出全部词条的路径与一句话摘要，供检索与导航使用。本次编译依据 `rag_vs_wiki.md` 新增 [[RAG 与 LLM Wiki 对比]] 与 [[知识编译]] 两个词条（来源：rag_vs_wiki.md）。

## 核心要点

- 索引路径为 `wiki/index.md`，每次编译后必须同步更新（来源：rag_vs_wiki.md）。
- 每条记录包含词条链接与一句话摘要，便于快速定位。

### 全部词条

- [Agent 记忆系统](topics/Agent 记忆系统.md)：为 Agent 提供跨轮次、跨会话状态保持的短期与长期记忆架构，解决无记忆导致的用户偏好与任务进展丢失问题。
- [Agentic RAG](topics/Agentic RAG.md)：将检索升级为 Agent 可自主决策的工具与循环动作，支持证据评估、问题拆解、换词检索、外部工具调用与多轮纠错。
- [LLM Wiki](topics/LLM Wiki.md)：将原始资料一次性或增量编译为结构化 Markdown 页面，提前建立概念链接与汇总索引。
- [LangChain](entities/LangChain.md)：早期 AI Agent 编排框架，提供 LCEL 链式编排与基础 AgentExecutor，适合线性或预设步骤任务。
- [LangGraph](entities/LangGraph.md)：以有向循环图建模 Agent 工作流，支持状态、条件边、持久化与断点恢复。
- [MCP Server](entities/MCP Server.md)：MCP 架构中暴露 Tools、Resources、Prompts 三类能力的服务端组件。
- [MCP（Model Context Protocol）](topics/MCP（Model Context Protocol）.md)：面向 AI 客户端的标准化客户端-服务端连接协议，将工具与资源接入从单应用硬编码中解耦。
- [RAG 与 LLM Wiki 对比](topics/RAG 与 LLM Wiki 对比.md)：对比“提问时动态检索原始切片”与“预先编译为结构化页面”两种知识供给路径在接入成本、跨文档关联与可追溯性上的取舍。
- [Tool 与 Function Calling](topics/Tool 与 Function Calling.md)：大模型依据 JSON Schema 决定是否调用工具并输出结构化参数，由宿主应用执行后回传结果的基础能力。
- [Wiki 索引](topics/Wiki 索引.md)：知识库总索引，列出全部词条路径与一句话摘要，并已纳入 MCP 与工具调用相关词条。
- [有向循环图（Cyclic State Graph）](topics/有向循环图（Cyclic State Graph）.md)：以 State、Node、Edge 构成可循环工作流，支持分支、重试和人工介入。
- [知识编译](topics/知识编译.md)：在提问发生之前，将原始资料一次性或增量转化为结构化 Markdown 页面，并提前建立概念链接与汇总索引的知识组织过程。
- [检索增强生成（RAG）](topics/检索增强生成（RAG）.md)：传统 RAG 在每次提问时动态检索原始切片，接入快但跨文档关联弱、需重复理解碎片。
- [短期记忆](topics/短期记忆.md)：Agent 在当前会话或单次任务中的工作记忆，承载上下文窗口、推理步骤与工具结果，并需压缩以防溢出。
- [记忆生命周期管理](topics/记忆生命周期管理.md)：围绕记忆的写入时机、去重合并、遗忘过期与低延迟检索四个核心问题的治理机制。
- [进阶 RAG](topics/进阶 RAG.md)：在传统 RAG 流水线基础上，通过检索前、检索中、检索后三阶段优化提升召回、精排与上下文质量。
- [长期记忆](topics/长期记忆.md)：Agent 跨会话持久保存的知识与状态，包含情景记忆、语义记忆与程序记忆三层。

## 关联词条

- [[LLM Wiki]]
- [[知识编译]]
- [[RAG 与 LLM Wiki 对比]]

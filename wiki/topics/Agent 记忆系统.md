---
sources:
  agent_memory_architecture.md: adb124f064dbe074418c0e61ecbf38286434dc49190a8399e1daf8fd359137e9
---

# Agent 记忆系统

## 概述

无记忆的 Agent 每次对话都像“失忆”，无法记住用户偏好、历史决策或跨会话任务进展。Agent 记忆系统即为此类问题设计的上下文与状态管理机制，通常划分为**短期记忆**与**长期记忆**两大类。（来源：agent_memory_architecture.md）

## 核心要点

- **短期记忆（Short-term / Working Memory）**：聚焦当前会话或单次任务执行过程中的上下文窗口内容、中间推理步骤与工具调用结果；在 LangGraph 中常通过线程级 State + Checkpointer 实现，同时需配合上下文压缩、滑动窗口或摘要机制，防止超出 Context Window 上限。（来源：agent_memory_architecture.md）

- **长期记忆（Long-term Memory）**：跨会话持久保存的知识与状态，通常分为三层——情景记忆（过往交互事件、任务执行轨迹与经验教训）、语义记忆（稳定事实、领域概念与结构化知识）、程序记忆（可复用的工作流规则、偏好配置或工具使用习惯）。（来源：agent_memory_architecture.md）

- **两类记忆的分工**：短期记忆服务于“当前这一次任务”的推理连续性，长期记忆服务于“跨会话”的身份一致性与经验复用；二者共同构成 Agent 的状态底座。（来源：agent_memory_architecture.md）

- **四个待解工程问题**：有效的 Memory 架构需要回答“何时写入、如何去重合并、何时遗忘/过期、如何低延迟检索”。（来源：agent_memory_architecture.md）

- **与检索体系的关系**：资料将向量库或 Markdown 知识库列为语义记忆的典型载体，因此语义记忆的读取环节天然与 [[检索增强生成（RAG）]] 的检索能力重合；把资料提前编译为结构化页面的 [[LLM Wiki]] 可作为语义记忆的一种组织形态。短期记忆的压缩与摘要处理，则与 [[进阶 RAG]] 中上下文质量优化的思路同源。（来源：agent_memory_architecture.md）

## 关联词条

- [[短期记忆]]
- [[长期记忆]]
- [[记忆生命周期管理]]
- [[检索增强生成（RAG）]]
- [[LLM Wiki]]
- [[Agentic RAG]]

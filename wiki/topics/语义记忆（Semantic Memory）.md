---
sources:
  agent_memory_architecture.md: adb124f064dbe074418c0e61ecbf38286434dc49190a8399e1daf8fd359137e9
---

# 语义记忆（Semantic Memory）

## 概述

语义记忆是 [[长期记忆]] 的三层结构之一，负责沉淀稳定事实、领域概念与结构化知识，典型载体为向量库或 Markdown 知识库（来源：agent_memory_architecture.md）。它剥离了事件的时间与情境，只保留“是什么”的抽象结论，因而比 [[情景记忆（Episodic Memory）]] 更稳定、更适合被反复检索（来源：agent_memory_architecture.md）。

## 核心要点

- **内容形态**：用户长期偏好、领域事实、概念定义与已确认的结论，而非一次性的对话过程（来源：agent_memory_architecture.md）。
- **存储载体**：向量库适合相似度召回，Markdown 知识库适合人工审阅与概念链接；两者可并存，前者服务检索、后者服务结构化理解（来源：agent_memory_architecture.md）。
- **与知识编译的关系**：将原始资料提前整理为带内部链接的 Markdown 页面，本质上就是把易变信息固化为语义记忆，可参考 [[知识编译]] 与 [[LLM Wiki]] 的做法（来源：agent_memory_architecture.md）。
- **去重合并是首要难题**：同一事实可能被多次写入，需在写入阶段做归一化与冲突消解，否则检索结果会自相矛盾，这正是 [[记忆生命周期管理]] 要解决的问题（来源：agent_memory_architecture.md）。
- **检索质量决定可用性**：语义记忆只有在低延迟、可被正确召回时才有价值，可结合 [[检索增强生成（RAG）]] 的检索与重排手段提升命中率（来源：agent_memory_architecture.md）。

## 关联词条

- [[Agent 记忆系统]]
- [[长期记忆]]
- [[情景记忆（Episodic Memory）]]
- [[程序记忆（Procedural Memory）]]
- [[记忆生命周期管理]]
- [[知识编译]]
- [[LLM Wiki]]
- [[检索增强生成（RAG）]]

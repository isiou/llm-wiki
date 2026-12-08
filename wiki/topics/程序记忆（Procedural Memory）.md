---
sources:
  agent_memory_architecture.md: adb124f064dbe074418c0e61ecbf38286434dc49190a8399e1daf8fd359137e9
---

# 程序记忆（Procedural Memory）

## 概述

程序记忆是 [[长期记忆]] 的三层结构之一，用于保存可复用的工作流规则、偏好配置与工具使用习惯（来源：agent_memory_architecture.md）。它承载的是“怎么做”的知识：当相似任务再次出现时，Agent 无需重新推理步骤，而是直接调用已固化的流程与配置（来源：agent_memory_architecture.md）。

## 核心要点

- **内容形态**：任务分解模板、工具调用顺序与参数约定、输出格式偏好、审批与人工介入规则（来源：agent_memory_architecture.md）。
- **与另两层的分工**：[[情景记忆（Episodic Memory）]] 记录具体事件，[[语义记忆（Semantic Memory）]] 记录稳定事实，程序记忆则记录可执行的动作序列，三者共同构成完整的 [[长期记忆]]（来源：agent_memory_architecture.md）。
- **落地方式**：可体现为提示模板、图结构定义或工具配置。在 [[LangGraph]] 中，工作流本身即以 [[有向循环图（Cyclic State Graph）]] 的形式固化节点与条件边，是程序记忆的天然载体（来源：agent_memory_architecture.md）。
- **与工具使用习惯的衔接**：工具的名称、参数结构与适用场景一旦稳定下来，就应从每次现推转为记忆复用，相关基础能力见 [[Tool 与 Function Calling]]（来源：agent_memory_architecture.md）。
- **变更需谨慎**：程序记忆直接决定行为路径，错误写入会系统性放大，因此其写入、合并与过期必须纳入 [[记忆生命周期管理]] 统一治理（来源：agent_memory_architecture.md）。

## 关联词条

- [[Agent 记忆系统]]
- [[长期记忆]]
- [[情景记忆（Episodic Memory）]]
- [[语义记忆（Semantic Memory）]]
- [[记忆生命周期管理]]
- [[LangGraph]]
- [[有向循环图（Cyclic State Graph）]]
- [[Tool 与 Function Calling]]

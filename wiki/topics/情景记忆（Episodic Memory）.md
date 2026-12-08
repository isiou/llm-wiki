---
sources:
  agent_memory_architecture.md: adb124f064dbe074418c0e61ecbf38286434dc49190a8399e1daf8fd359137e9
---

# 情景记忆（Episodic Memory）

## 概述

情景记忆是 [[长期记忆]] 的三层结构之一，用于记录 Agent 过往的交互事件、任务执行轨迹与经验教训（来源：agent_memory_architecture.md）。它回答的是“在什么时间、什么情境下发生过什么”，与沉淀稳定事实的 [[语义记忆（Semantic Memory）]] 形成互补：前者是具体经历的流水，后者是从经历中抽出的抽象知识（来源：agent_memory_architecture.md）。

## 核心要点

- **内容形态**：以事件为单位保存交互记录、任务步骤序列、调用过的工具与最终结果，以及成功或失败的经验结论（来源：agent_memory_architecture.md）。
- **核心价值**：让 Agent 在新任务中复用历史路径、避免重复踩坑，是 [[Agent 记忆系统]] 区别于“每次对话都失忆”的关键能力（来源：agent_memory_architecture.md）。
- **与短期记忆的边界**：[[短期记忆]] 只覆盖当前会话或单次任务，随会话结束而消失；情景记忆需跨会话持久化，因此写入动作发生在任务结束或关键节点之后（来源：agent_memory_architecture.md）。
- **治理要求**：情景记忆增长最快、冗余最多，必须纳入 [[记忆生命周期管理]]，明确“何时写入、如何去重合并、何时遗忘/过期、如何低延迟检索”四个问题的处理策略（来源：agent_memory_architecture.md）。
- **实现载体**：在 [[LangGraph]] 中可借助线程级 State + Checkpointer 保存会话轨迹，再将沉淀后的轨迹抽取为长期情景条目（来源：agent_memory_architecture.md）。

## 关联词条

- [[Agent 记忆系统]]
- [[长期记忆]]
- [[短期记忆]]
- [[语义记忆（Semantic Memory）]]
- [[程序记忆（Procedural Memory）]]
- [[记忆生命周期管理]]
- [[LangGraph]]

---
sources:
  advanced_and_agentic_rag.md: 58d2d0f8235a0e24b7c1336551a42b456be19c02333b2d0dd6a2763c88b494d2
---

# 查询改写（Query Rewrite）

## 概述

查询改写是[[进阶 RAG]]流水线中“检索前（Pre-retrieval）”阶段的核心优化手段：在真正发起检索之前，先把用户的原始问题改写为更适合检索引擎理解的查询形式，从而缓解单一向量检索召回不全、无关切片干扰的问题（来源：advanced_and_agentic_rag.md）。

## 核心要点

- **定位**：属于检索前优化，与元数据过滤（Metadata Filtering）同属一类，作用于“检索动作发生之前”的查询侧（来源：advanced_and_agentic_rag.md）。
- **主要解决的问题**：用户提问往往口语化、包含指代、上下文省略或使用与文档不一致的术语，直接拿原问题做向量检索容易召回失败；改写可将其规范化为检索友好的表述（来源：advanced_and_agentic_rag.md）。
- **多查询扩展（Multi-Query）**：一次改写出多个语义等价的查询并行检索，再合并结果，用查询多样性换取召回率，属于查询改写的扩展形态（来源：advanced_and_agentic_rag.md）。
- **在[[Agentic RAG]]中的升级**：查询改写从流水线里的固定步骤，变为 Agent 在评估“证据不足”后可自主触发的动作——Agent 可以先检索一次、判断结果是否充分，若不足则拆解子问题或更换关键词再次检索（来源：advanced_and_agentic_rag.md）。
- **与检索中优化的关系**：改写解决“问得不对”，[[混合检索（Hybrid Search）]]与[[重排序（Reranker）]]解决“检索与排序不准”，二者常组合使用（来源：advanced_and_agentic_rag.md）。

## 关联词条

- [[进阶 RAG]]
- [[Agentic RAG]]
- [[检索增强生成（RAG）]]
- [[混合检索（Hybrid Search）]]
- [[重排序（Reranker）]]
- [[Tool 与 Function Calling]]

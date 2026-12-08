---
sources:
  advanced_and_agentic_rag.md: 58d2d0f8235a0e24b7c1336551a42b456be19c02333b2d0dd6a2763c88b494d2
---

# 父子文档检索（Parent Document Retriever）

## 概述

父子文档检索是[[进阶 RAG]]“检索中（Retrieval）”阶段的一种切片与回取策略：文档被组织为父块与子块两级，检索时用粒度更小的子块做相似度匹配，命中后返回该子块所属的父块作为上下文（来源：advanced_and_agentic_rag.md）。

## 核心要点

- **要解决的矛盾**：切片越小，向量语义越聚焦、匹配越准，但上下文越破碎；切片越大，语境完整但语义被稀释、匹配变差。父子结构把“匹配用的块”和“喂给模型的块”解耦（来源：advanced_and_agentic_rag.md）。
- **工作方式**：子块负责检索命中，父块负责提供完整上下文，从而缓解传统固定流水线中“缺乏上下文连贯性”的问题（来源：advanced_and_agentic_rag.md）。
- **在流水线中的位置**：与[[混合检索（Hybrid Search）]]、[[重排序（Reranker）]]同属检索中优化，可与二者叠加使用；上下文的最终瘦身由检索后阶段的上下文压缩与相关性过滤完成（来源：advanced_and_agentic_rag.md）。
- **对 Agent 化的意义**：在[[Agentic RAG]]中，Agent 需要评估“检索到的证据是否充分”，父块提供的完整语境能让这种评估更可靠，减少因片段割裂而误判证据不足、反复重检的情况（来源：advanced_and_agentic_rag.md）。

## 关联词条

- [[进阶 RAG]]
- [[Agentic RAG]]
- [[混合检索（Hybrid Search）]]
- [[重排序（Reranker）]]
- [[检索增强生成（RAG）]]

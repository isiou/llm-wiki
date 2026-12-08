---
sources:
  advanced_and_agentic_rag.md: 58d2d0f8235a0e24b7c1336551a42b456be19c02333b2d0dd6a2763c88b494d2
---

# 进阶 RAG

## 概述

进阶 RAG 面向传统 Naive RAG 的固定“文档分块 → 向量化 → Top-K 相似度检索 → 拼入 Prompt 生成”流水线（来源：advanced_and_agentic_rag.md）。当查询复杂、需要多跳推理或涉及专业术语时，单一向量检索容易出现召回不全、无关切片干扰或上下文连贯性不足（来源：advanced_and_agentic_rag.md）。因此，进阶 RAG 在保留 RAG 骨架的同时，引入检索前、检索中与检索后的工程化优化，并与 [[检索增强生成（RAG）]] 的基础范式相衔接（来源：advanced_and_agentic_rag.md）。

## 核心要点

- **检索前优化**：查询改写（Query Rewrite）、多查询扩展（Multi-Query）、元数据过滤（Metadata Filtering），用于提升查询表达与检索范围匹配度（来源：advanced_and_agentic_rag.md）。
- **检索中优化**：混合检索（BM25 关键词 + 稠密向量）、重排序模型（Reranker）精排、父子文档检索（Parent Document Retriever），用于兼顾关键词命中、语义召回与上下文完整性（来源：advanced_and_agentic_rag.md）。
- **检索后优化**：上下文压缩、相关性过滤与引用溯源校验，用于降低无关切片干扰并增强生成证据质量（来源：advanced_and_agentic_rag.md）。
- **定位差异**：进阶 RAG 仍以固定 RAG 流程为骨架，通过组件化优化提升证据质量；[[Agentic RAG]] 则进一步把检索升级为 Agent 可自主决策的循环动作（来源：advanced_and_agentic_rag.md）。

## 关联词条

- [[检索增强生成（RAG）]]
- [[Agentic RAG]]
- [[Wiki 索引]]

---
sources:
  advanced_and_agentic_rag.md: 58d2d0f8235a0e24b7c1336551a42b456be19c02333b2d0dd6a2763c88b494d2
---

# 混合检索（Hybrid Search）

## 概述

混合检索是[[进阶 RAG]]中“检索中（Retrieval）”阶段的核心优化手段，指在同一次检索中并行使用 BM25 关键词检索与稠密向量检索，并将两路结果融合，从而同时获得精确词项匹配与语义相似匹配的能力（来源：advanced_and_agentic_rag.md）。

## 核心要点

- **组合方式**：BM25 负责关键词精确匹配，稠密向量负责语义相似；两者互补，构成进阶 RAG 检索阶段的基础配置（来源：advanced_and_agentic_rag.md）。
- **解决的问题**：单一向量检索在面对复杂查询、多跳推理或专业术语时，容易出现召回不全、无关切片干扰、上下文不连贯等问题；关键词通道可补回专有名词、产品编号、缩写等向量模型容易模糊化的信号（来源：advanced_and_agentic_rag.md）。
- **在流水线中的位置**：位于检索前优化（如[[查询改写（Query Rewrite）]]、多查询扩展、元数据过滤）之后，检索后优化（上下文压缩、相关性过滤、引用溯源校验）之前（来源：advanced_and_agentic_rag.md）。
- **常见搭配**：混合检索产出候选集后，通常交由[[重排序（Reranker）]]进行精排；若配合父子文档检索（Parent Document Retriever），则用小块做匹配、用父块补全上下文（来源：advanced_and_agentic_rag.md）。
- **演进方向**：在[[Agentic RAG]]中，检索不再是固定前置步骤，Agent 可自主决定何时、用哪种检索通道，并在证据不足时更换关键词或调用 MCP 暴露的外部知识库工具再次检索（来源：advanced_and_agentic_rag.md）。

## 关联词条

- [[进阶 RAG]]
- [[Agentic RAG]]
- [[检索增强生成（RAG）]]
- [[查询改写（Query Rewrite）]]
- [[重排序（Reranker）]]
- [[MCP（Model Context Protocol）]]

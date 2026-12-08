---
sources:
  advanced_and_agentic_rag.md: 58d2d0f8235a0e24b7c1336551a42b456be19c02333b2d0dd6a2763c88b494d2
---

# 重排序（Reranker）

## 概述

重排序模型（Reranker）是[[进阶 RAG]]流水线“检索中（Retrieval）”阶段的一环：在向量检索或[[混合检索（Hybrid Search）]]给出 Top-K 候选之后，用专门的相关性模型对候选切片重新打分排序，把与问题真正相关的片段排到前面，再拼入 Prompt（来源：advanced_and_agentic_rag.md）。

## 核心要点

- **与初检的分工**：初检（向量检索 / 混合检索）追求召回，速度快但排序粗糙；重排序追求精度，对少量候选做更精细的相关性判断（来源：advanced_and_agentic_rag.md）。
- **收益**：缓解“无关切片干扰”与“上下文连贯性不足”问题，提升最终喂给大模型的上下文质量，是进阶 RAG 相对传统固定流水线的关键改进之一（来源：advanced_and_agentic_rag.md）。
- **代价**：属于检索链路中的额外计算步骤，会增加单次检索延迟，因此通常只对 Top-K 候选集精排，而非对全库重排（来源：advanced_and_agentic_rag.md）。
- **在链路中的位置**：位于检索前优化（[[查询改写（Query Rewrite）]]等）与检索后优化（上下文压缩、相关性过滤、引用溯源校验）之间，常与父子文档检索搭配使用（来源：advanced_and_agentic_rag.md）。
- **在 Agent 化流程中的角色**：在[[Agentic RAG]]的多轮检索循环中，重排序结果可作为 Agent 判断“证据是否充分”的输入，若仍不足则触发问题拆解、换词检索或调用外部工具（来源：advanced_and_agentic_rag.md）。

## 关联词条

- [[进阶 RAG]]
- [[Agentic RAG]]
- [[混合检索（Hybrid Search）]]
- [[查询改写（Query Rewrite）]]
- [[检索增强生成（RAG）]]

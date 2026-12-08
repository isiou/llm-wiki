# 从传统 RAG 到 Agentic RAG

传统 Naive RAG 采用“文档分块 -> 向量化 -> Top-K 相似度检索 -> 拼入 Prompt 生成”的固定流水线。面对复杂查询、多跳推理或专业术语时，单一向量检索常出现召回不全、无关切片干扰或缺乏上下文连贯性的问题。

进阶 RAG 引入了多种优化手段：

- **检索前（Pre-retrieval）**：查询改写（Query Rewrite）、多查询扩展（Multi-Query）、元数据过滤（Metadata Filtering）。
- **检索中（Retrieval）**：混合检索（BM25 关键词 + 稠密向量）、重排序模型（Reranker）精排、父子文档检索（Parent Document Retriever）。
- **检索后（Post-retrieval）**：上下文压缩、相关性过滤与引用溯源校验。

**Agentic RAG** 则把检索从“固定前置步骤”升级为“Agent 可自主决策的工具与循环动作”。Agent 可以先检索一次，评估结果是否充分；若证据不足，则拆解子问题、更换关键词或调用 MCP 暴露的外部知识库工具再次检索，甚至结合 LangGraph 实现多轮检索与自我纠错。

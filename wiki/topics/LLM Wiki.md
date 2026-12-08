---
sources:
  rag_vs_wiki.md: 9565a3d210716080a1484847af649e53772e1438ecf2943b92f9612c3c1e44c1
---

# LLM Wiki

## 概述

[[LLM Wiki]] 是一种知识库组织思路：将原始资料一次性或增量编译为结构化 Markdown 页面，而不是仅在提问时临时检索原始切片（来源：rag_vs_wiki.md）。

## 核心要点

- 编译方式：对原始资料进行一次性或增量编译，产出结构化 Markdown 页面（来源：rag_vs_wiki.md）。
- 结构建设：提前建立概念链接和汇总索引（来源：rag_vs_wiki.md）。
- 问答收益：让后续问答更连贯、可追溯（来源：rag_vs_wiki.md）。
- 与 RAG 的差异：[[检索增强生成（RAG）]] 每次提问时动态检索原始切片，而 LLM Wiki 强调预先编译和复用结构化页面（来源：rag_vs_wiki.md）。

## 关联词条

- [[检索增强生成（RAG）]]：动态检索原始切片的传统方案，作为对比基线（来源：rag_vs_wiki.md）。
- [[Wiki 索引]]：LLM Wiki 汇总索引的落地形式，列出全部词条路径与摘要。

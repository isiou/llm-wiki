# LLM Wiki

一个基于大语言模型（LLM）编译维护的个人与团队结构化知识库工具。

与传统 RAG 在每次提问时临时检索原始文本碎片不同，LLM Wiki 采用“写入时编译、查询时精读”的三层架构：原始资料保持只读归档，LLM 负责从中提炼实体与主题、生成结构化 Markdown 词条、建立双向链接（`[[词条名]]`）并持续维护总索引，让知识库随着资料积累产生复利效应。

## 核心特性

- 三层知识库架构：原始资料层（`raw/`）、LLM 维护的维基层（`wiki/`）、规范与状态追踪层（`SCHEMA.md` & `.wiki_state.json`）职责分离，清晰可控。

- 双链与溯源机制：自动为关联概念建立 `[[词条名]]` 内部链接，并为关键结论标注来源文件，可直接用 Obsidian 打开查看知识图谱。

- 增量与差异更新：基于 SHA-256 哈希台账跳过未修改的原始文档；当源文件更新时，对已有词条执行语义级合并与去重，而非简单追加拼接。

- 兼容多模型后端：基于 OpenAI 兼容协议封装，支持 OpenAI、DeepSeek、Qwen 以及本地 Ollama 等服务。

- 现代 Python 工具链：使用 `uv` 管理虚拟环境与依赖，开箱即用。

## 目录结构

```
llm-wiki/
├── raw/                        # 原始资料层（只读归档，存放待编译的 Markdown 或 txt 文档）
├── wiki/                       # LLM 编译维护的知识库层
│   ├── index.md                # 全局词条总索引（路径 + 一句话摘要）
│   ├── entities/               # 实体与核心概念词条
│   └── topics/                 # 跨文档综合主题词条
├── src/
│   └── llm_wiki/
│       ├── __init__.py
│       ├── store.py            # 配置、状态、索引与溯源公共读写
│       ├── engine.py           # 基于索引的问答引擎
│       ├── incremental.py      # 基于哈希台账的增量扫描与词条合并
│       ├── lint.py             # 知识库巡检与溯源回填
│       └── cli.py              # Typer 命令行入口
├── SCHEMA.md                   # Wiki 编写规范（格式、双链、溯源约束）
├── .wiki_state.json            # 增量编译状态台账
├── .env.example                # API 密钥与模型配置示例
└── pyproject.toml              # uv 项目与依赖配置
```

## 快速开始

### 1. 环境准备与依赖安装

确保本地已安装 [uv](https://docs.astral.sh/uv/)，在项目根目录同步依赖：

```pwsh
uv sync
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 文件，填入 LLM API 配置。`LLM_WIKI_HOME` 指定知识库根目录，留空时使用当前工作目录。

### 3. 放入原始资料并编译入库

将原始笔记或资料放入 `raw/` 目录，然后运行编译命令：

```pwsh
# 编译单个原始文档
uv run llm-wiki ingest raw/example.md

# 批量增量编译 raw/ 下所有新增或修改的文档
uv run llm-wiki sync

# 忽略哈希强制重新编译
uv run llm-wiki sync --force
```

### 4. 基于 Wiki 知识库提问

系统会先检索 `wiki/index.md` 定位相关词条，再加载对应正文生成带引用来源的回答：

```pwsh
uv run llm-wiki ask "LangGraph 是如何与 MCP、Agentic RAG 以及 Memory 协同工作的？"
```

### 5. 知识库巡检

```pwsh
uv run llm-wiki lint
# 从正文的来源标注回填缺失的溯源信息
uv run llm-wiki lint --fix
```

## 工作原理

1. 编译入库（Ingest）：读取 `raw/` 中的文档与当前 `wiki/index.md`，依据 `SCHEMA.md` 规范提炼实体（`entities/`）和主题（`topics/`）词条，并更新总索引。

2. 增量更新（Incremental Merge）：通过 `.wiki_state.json` 记录每个源文件的 SHA-256 哈希。未变更的文件直接跳过；已修改的文件在生成新要点后，与已有同名 Markdown 词条进行语义合并与去重，避免重复段落堆积。

3. 两阶段问答（Index-guided Query）：先由 LLM 根据 `index.md` 选出最相关的若干词条路径，再精准加载词条正文回答问题，兼顾上下文信噪比与跨文档推理深度。

## 格式化

```pwsh
# 安装提交前格式化钩子
bash scripts/install-hooks.sh

# 全量格式化：ruff 处理 Python，prettier 处理 Markdown
bash scripts/format.sh

# 仅检查 Markdown 格式
npm run format:check
```

## 回归测试

```pwsh
uv run python -m unittest discover -s tests -v
```

## 持续集成

- 工作流位于 `.github/workflows/ci.yml`，在 `master` 的 push 与 pull request 上执行检查。
- 检查项：ruff 格式、ruff lint、prettier 格式、unittest、Wiki lint。
- `v*` 标签通过检查后执行 `uv build`，并上传 `dist/` 构建产物。
- 本地执行等价检查：`bash scripts/ci.sh`。

## 扩展建议

- Obsidian 可视化：将 `wiki/` 目录作为 Obsidian Vault 打开，即可浏览双向链接与知识图谱。

- Wiki 健全性巡检（Lint）：定期扫描 `[[双链]]` 断链、重复词条与跨文档事实冲突，保持知识库长期整洁。

- 混合检索（LLM Wiki + RAG）：当原始档案达到数万篇规模时，用 LLM Wiki 沉淀核心高频知识，长尾冷数据接入向量检索作为兜底。

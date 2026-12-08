# src/llm_wiki/engine.py
import os
import re
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_client() -> tuple[OpenAI, str]:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("未配置 OPENAI_API_KEY")

    base_url = os.getenv("OPENAI_BASE_URL")
    if not base_url:
        raise RuntimeError("未配置 OPENAI_BASE_URL")

    model = os.getenv("LLM_MODEL")
    if not model:
        raise RuntimeError("未配置 LLM_MODEL")

    client = (
        OpenAI(api_key=api_key, base_url=base_url)
        if base_url
        else OpenAI(api_key=api_key)
    )
    return client, model


def sanitize_slug(name: str) -> str:
    cleaned = re.sub(r'[\\/:*?"<>|]+', "_", name.strip())
    return cleaned or "untitled"


def load_wiki_index(wiki_dir: Path) -> str:
    index_path = wiki_dir / "index.md"
    return (
        index_path.read_text(encoding="utf-8")
        if index_path.exists()
        else "（当前知识库尚无词条）"
    )


def ingest_document(raw_file: Path, wiki_dir: Path, schema_path: Path) -> list[str]:
    if not raw_file.exists():
        raise FileNotFoundError(f"原始文件不存在: {raw_file}")

    client, model = get_client()
    schema_text = (
        schema_path.read_text(encoding="utf-8") if schema_path.exists() else ""
    )
    raw_content = raw_file.read_text(encoding="utf-8")
    current_index = load_wiki_index(wiki_dir)

    prompt = f"""
    你将原始资料编译为结构化 Wiki 词条。请严格遵守以下规范：
    
    <SCHEMA>
    {schema_text}
    </SCHEMA>

    <CURRENT_WIKI_INDEX>
    {current_index}
    </CURRENT_WIKI_INDEX>

    <RAW_SOURCE filename="{raw_file.name}">
    {raw_content}
    </RAW_SOURCE>

    请输出 1 到 4 个词条，每个词条必须严格使用以下包裹格式：
    <<<PAGE type="entity|topic" title="词条标题" summary="一句话摘要">>>
    （这里是完整的 Markdown 词条正文）
    <<<END_PAGE>>>
    """

    resp = client.chat.completions.create(
        model=model,
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": "你是一个严谨的知识库编译助手，擅长提炼结构化笔记与概念关联。",
            },
            {"role": "user", "content": prompt},
        ],
    )
    output_text = resp.choices[0].message.content or ""

    pattern = re.compile(
        r'<<<PAGE\s+type="(entity|topic)"\s+title="([^"]+)"\s+summary="([^"]+)">>>\s*(.*?)\s*<<<END_PAGE>>>',
        re.DOTALL,
    )
    matches = pattern.findall(output_text)
    if not matches:
        raise ValueError(f"模型未按预期格式输出词条，原始输出：\n{output_text}")

    written_files: list[str] = []
    index_entries: dict[str, str] = {}

    # 保留已有索引条目
    index_path = wiki_dir / "index.md"
    if index_path.exists():
        for line in index_path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^- \[([^\]]+)\]\(([^)]+)\)：(.+)$", line.strip())
            if m:
                index_entries[m.group(2)] = (
                    f"- [{m.group(1)}]({m.group(2)})：{m.group(3)}"
                )

    for page_type, title, summary, body in matches:
        sub_dir = wiki_dir / ("entities" if page_type == "entity" else "topics")
        sub_dir.mkdir(parents=True, exist_ok=True)
        slug = sanitize_slug(title)
        target_file = sub_dir / f"{slug}.md"

        # 若已存在同名词条，合并追加新内容；否则直接写入
        if target_file.exists():
            existing = target_file.read_text(encoding="utf-8")
            merged = f"{existing.rstrip()}\n\n---\n\n### 补充更新（来自 {raw_file.name}）\n\n{body.strip()}\n"
            target_file.write_text(merged, encoding="utf-8")
        else:
            target_file.write_text(body.strip() + "\n", encoding="utf-8")

        rel_path = target_file.relative_to(wiki_dir).as_posix()
        written_files.append(rel_path)
        index_entries[rel_path] = f"- [{title}]({rel_path})：{summary}"

    index_lines = ["# LLM Wiki 词条总索引", ""] + sorted(index_entries.values())
    index_path.write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    return written_files


def ask_wiki(question: str, wiki_dir: Path) -> str:
    client, model = get_client()
    index_text = load_wiki_index(wiki_dir)

    # 根据总索引挑选最相关的词条路径
    select_prompt = f"""
    根据以下 Wiki 索引，选出回答问题最相关的最多 5 个相对路径（每行一个路径，不需要多余解释；若无相关词条输出 NONE）：

    索引：
    {index_text}

    问题：{question}
    """
    sel_resp = client.chat.completions.create(
        model=model,
        temperature=0,
        messages=[{"role": "user", "content": select_prompt}],
    )
    selected_raw = (sel_resp.choices[0].message.content or "").strip()

    context_parts: list[str] = []
    if selected_raw and selected_raw != "NONE":
        for line in selected_raw.splitlines():
            rel = line.strip().lstrip("- ").strip("`")
            candidate = (wiki_dir / rel).resolve()
            if (
                wiki_dir.resolve() in candidate.parents
                and candidate.exists()
                and candidate.suffix == ".md"
            ):
                context_parts.append(
                    f"### 文件：{rel}\n{candidate.read_text(encoding='utf-8')}"
                )

    wiki_context = (
        "\n\n---\n\n".join(context_parts)
        if context_parts
        else "（未检索到直接匹配的词条正文）"
    )

    answer_prompt = f"""
    请仅依据以下 Wiki 词条内容回答用户问题。如果词条中未提及，请明确说明，不要编造；回答末尾列出参考的词条文件名。

    <WIKI_CONTEXT>
    {wiki_context}
    </WIKI_CONTEXT>

    问题：{question}
    """
    
    ans_resp = client.chat.completions.create(
        model=model,
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": "你是一个基于个人 Wiki 知识库作答的严谨助手。",
            },
            {"role": "user", "content": answer_prompt},
        ],
    )
    return ans_resp.choices[0].message.content or ""

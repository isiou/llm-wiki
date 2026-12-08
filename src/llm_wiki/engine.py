import os
from pathlib import Path

from llm_wiki.store import (
    DEFAULT_MAX_CONTEXT_CHARS,
    MAX_SELECTED_PAGES,
    get_client,
    load_index_text,
    parse_index_entries,
)


def select_pages(
    select_output: str, wiki_dir: Path, allowed: set[str], max_chars: int
) -> tuple[list[str], list[str]]:
    seen: set[str] = set()
    used: list[str] = []
    parts: list[str] = []
    remaining = max_chars
    root = wiki_dir.resolve()
    for raw_line in select_output.splitlines():
        rel = raw_line.strip().lstrip("- ").strip("`").strip()
        if not rel or rel in seen or rel not in allowed:
            continue
        candidate = (wiki_dir / rel).resolve()
        if root not in candidate.parents or not candidate.is_file() or candidate.suffix != ".md":
            continue
        text = candidate.read_text(encoding="utf-8")
        if len(text) > remaining:
            text = text[:remaining] + "\n…（已截断）"
        parts.append(f"### 文件：{rel}\n{text}")
        used.append(rel)
        seen.add(rel)
        remaining -= len(text)
        if len(used) >= MAX_SELECTED_PAGES or remaining <= 0:
            break
    return used, parts


def ask_wiki(question: str, wiki_dir: Path) -> str:
    client, model = get_client()
    index_text = load_index_text(wiki_dir)
    allowed = set(parse_index_entries(index_text))
    select_prompt = f"根据以下 Wiki 索引，最多选出 {MAX_SELECTED_PAGES} 个最相关的相对路径，每行一个路径，不要输出其他内容；若无相关词条输出 NONE。\n\n索引：\n{index_text}\n\n问题：{question}"
    select_response = client.chat.completions.create(
        model=model,
        temperature=0,
        messages=[{"role": "user", "content": select_prompt}],
    )
    selected_raw = select_response.choices[0].message.content.strip()
    max_chars = int(os.getenv("LLM_WIKI_MAX_CONTEXT_CHARS", str(DEFAULT_MAX_CONTEXT_CHARS)))
    used, context_parts = select_pages(selected_raw, wiki_dir, allowed, max_chars)
    wiki_context = (
        "\n\n---\n\n".join(context_parts) if context_parts else "（未检索到直接匹配的词条正文）"
    )
    answer_prompt = f"仅依据以下 Wiki 词条内容回答问题。未提及的内容明确说明，不要编造。引用时在句末标注 [来源：相对路径]。\n\n<WIKI_CONTEXT>\n{wiki_context}\n</WIKI_CONTEXT>\n\n问题：{question}"
    answer_response = client.chat.completions.create(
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
    answer = answer_response.choices[0].message.content.strip()
    if not used:
        return answer
    references = "\n".join(f"- {rel}" for rel in used)
    return f"{answer}\n\n## 参考词条\n{references}\n"

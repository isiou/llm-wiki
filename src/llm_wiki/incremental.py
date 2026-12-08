from pathlib import Path

from openai import OpenAI

from llm_wiki.store import (
    compute_sha256,
    get_client,
    load_index_text,
    load_state,
    parse_frontmatter_sources,
    parse_index_entries,
    parse_pages,
    render_frontmatter,
    sanitize_slug,
    save_state,
    strip_frontmatter,
    utc_now,
)


def merge_existing_page(
    client: OpenAI,
    model: str,
    existing_markdown: str,
    new_draft_markdown: str,
    title: str,
    source_name: str,
    schema_text: str,
) -> str:
    prompt = f"请将新增增量内容融合进现有 Wiki 词条，消除重复表述，更新过时细节，保持双链与来源标注规范。\n\n<SCHEMA>\n{schema_text}\n</SCHEMA>\n\n<词条标题>\n{title}\n</词条标题>\n\n<来源文件>\n{source_name}\n</来源文件>\n\n<现有词条>\n{existing_markdown}\n</现有词条>\n\n<新增增量内容>\n{new_draft_markdown}\n</新增增量内容>\n\n请直接输出合并后的完整 Markdown 词条正文："
    response = client.chat.completions.create(
        model=model,
        temperature=0.2,
        messages=[
            {"role": "system", "content": "你是严谨的 Wiki 知识库维护者，擅长去重合并与增量更新。"},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content.strip()


def ingest_incremental(
    raw_dir: Path,
    wiki_dir: Path,
    schema_path: Path,
    state_path: Path,
    force: bool = False,
    files: list[Path] | None = None,
) -> dict[str, list[str]]:
    raw_files = sorted(raw_dir.rglob("*.md")) if files is None else sorted(files)
    client, model = get_client()
    schema_text = schema_path.read_text(encoding="utf-8")
    state = load_state(state_path)
    files_state: dict = state.setdefault("files", {})
    index_entries = parse_index_entries(load_index_text(wiki_dir))
    report: dict[str, list[str]] = {"skipped": [], "updated": []}

    for raw_file in raw_files:
        file_key = raw_file.relative_to(raw_dir).as_posix()
        current_hash = compute_sha256(raw_file)
        previous = files_state.get(file_key)
        if not force and previous and previous.get("sha256") == current_hash:
            report["skipped"].append(file_key)
            continue

        raw_content = raw_file.read_text(encoding="utf-8")
        current_index = "\n".join(sorted(index_entries.values())) or "（当前知识库尚无词条）"
        mode_hint = (
            "该源文件此前已入库，请重点提炼新增或修改的知识要点。"
            if previous
            else "该源文件首次入库，请系统提炼核心实体与主题词条。"
        )
        prompt = f'{mode_hint}\n\n<SCHEMA>\n{schema_text}\n</SCHEMA>\n\n<CURRENT_WIKI_INDEX>\n{current_index}\n</CURRENT_WIKI_INDEX>\n\n<RAW_SOURCE filename="{file_key}">\n{raw_content}\n</RAW_SOURCE>\n\n请输出 1 到 4 个词条，严格使用以下格式：\n<<<PAGE type="entity|topic" title="词条标题" summary="一句话摘要">>>\n（完整 Markdown 正文）\n<<<END_PAGE>>>'
        response = client.chat.completions.create(
            model=model,
            temperature=0.2,
            messages=[
                {"role": "system", "content": "你是一个严谨的知识库编译助手。"},
                {"role": "user", "content": prompt},
            ],
        )
        matches = parse_pages(response.choices[0].message.content)
        touched_pages: list[str] = []

        for page_type, title, summary, body in matches:
            sub_dir = wiki_dir / ("entities" if page_type == "entity" else "topics")
            sub_dir.mkdir(parents=True, exist_ok=True)
            target_file = sub_dir / f"{sanitize_slug(title)}.md"
            existing = target_file.read_text(encoding="utf-8") if target_file.exists() else ""
            sources = parse_frontmatter_sources(existing)
            sources[file_key] = current_hash
            if existing:
                merged = merge_existing_page(
                    client=client,
                    model=model,
                    existing_markdown=strip_frontmatter(existing),
                    new_draft_markdown=body.strip(),
                    title=title,
                    source_name=file_key,
                    schema_text=schema_text,
                )
            else:
                merged = body.strip()
            target_file.write_text(render_frontmatter(sources) + merged + "\n", encoding="utf-8")
            rel_path = target_file.relative_to(wiki_dir).as_posix()
            touched_pages.append(rel_path)
            index_entries[rel_path] = f"- [{title}]({rel_path})：{summary}"

        files_state[file_key] = {
            "sha256": current_hash,
            "updated_at": utc_now(),
            "pages": touched_pages,
        }
        report["updated"].append(file_key)

    wiki_dir.mkdir(parents=True, exist_ok=True)
    index_path = wiki_dir / "index.md"
    index_lines = ["# LLM Wiki 词条总索引", ""] + sorted(index_entries.values())
    index_path.write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    save_state(state_path, state)
    return report

# src/llm_wiki/incremental.py
import hashlib
import json
import os
import re
from datetime import datetime, timezone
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


def compute_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def load_state(state_path: Path) -> dict:
    if not state_path.exists():
        return {"files": {}}
    return json.loads(state_path.read_text(encoding="utf-8"))


def save_state(state_path: Path, state: dict) -> None:
    state_path.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def sanitize_slug(name: str) -> str:
    cleaned = re.sub(r'[\\/:*?"<>|]+', "_", name.strip())
    return cleaned or "untitled"


def load_index_text(wiki_dir: Path) -> str:
    index_path = wiki_dir / "index.md"
    return (
        index_path.read_text(encoding="utf-8")
        if index_path.exists()
        else "（当前知识库尚无词条）"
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
    """对已存在词条做语义级合并、去重与冲突消解"""
    prompt = f"""
    你正在对已有的 Wiki 词条进行增量合并更新。请将新增增量内容融合进现有词条，消除重复表述，更新过时细节，并保持结构清晰与双链/来源标注规范。

    <SCHEMA>
    {schema_text}
    </SCHEMA>

    <词条标题>
    {title}
    </词条标题>

    <来源文件>
    {source_name}
    </来源文件>

    <现有词条>
    {existing_markdown}
    </现有词条>

    <新增增量内容>
    {new_draft_markdown}
    </新增增量内容>

    请直接输出合并后的完整 Markdown 词条正文（不要包裹在代码块中）：
    """
    resp = client.chat.completions.create(
        model=model,
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": "你是严谨的 Wiki 知识库维护者，擅长去重合并与增量更新。",
            },
            {"role": "user", "content": prompt},
        ],
    )
    return (resp.choices[0].message.content or existing_markdown).strip()


def ingest_incremental(
    raw_dir: Path,
    wiki_dir: Path,
    schema_path: Path,
    state_path: Path,
    force: bool = False,
) -> dict[str, list[str]]:
    """增量扫描 raw_dir 下的 .md 文件，仅编译新增或修改的文件"""
    client, model = get_client()
    schema_text = (
        schema_path.read_text(encoding="utf-8") if schema_path.exists() else ""
    )
    state = load_state(state_path)
    files_state: dict = state.setdefault("files", {})

    index_path = wiki_dir / "index.md"
    index_entries: dict[str, str] = {}
    if index_path.exists():
        for line in index_path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^- \[([^\]]+)\]\(([^)]+)\)：(.+)$", line.strip())
            if m:
                index_entries[m.group(2)] = (
                    f"- [{m.group(1)}]({m.group(2)})：{m.group(3)}"
                )

    summary_report: dict[str, list[str]] = {"skipped": [], "updated": []}
    raw_files = sorted(raw_dir.glob("*.md"))

    for raw_file in raw_files:
        file_key = raw_file.name
        current_hash = compute_sha256(raw_file)
        prev_record = files_state.get(file_key)

        if not force and prev_record and prev_record.get("sha256") == current_hash:
            summary_report["skipped"].append(file_key)
            continue

        raw_content = raw_file.read_text(encoding="utf-8")
        current_index = (
            "\n".join(sorted(index_entries.values())) or "（当前知识库尚无词条）"
        )

        # 若曾编译过该文件，提示模型聚焦最新变动
        mode_hint = (
            "该源文件此前已入库，此次检测到内容变更。请重点提炼新增或修改的知识要点，并与现有索引对齐。"
            if prev_record
            else "该源文件首次入库，请系统提炼核心实体与主题词条。"
        )

        prompt = f"""
        {mode_hint}

        <SCHEMA>
        {schema_text}
        </SCHEMA>

        <CURRENT_WIKI_INDEX>
        {current_index}
        </CURRENT_WIKI_INDEX>

        <RAW_SOURCE filename="{file_key}">
        {raw_content}
        </RAW_SOURCE>

        请输出 1 到 4 个词条，严格使用以下格式：
        <<<PAGE type="entity|topic" title="词条标题" summary="一句话摘要">>>
        （完整 Markdown 正文）
        <<<END_PAGE>>>
        """
        resp = client.chat.completions.create(
            model=model,
            temperature=0.2,
            messages=[
                {"role": "system", "content": "你是一个严谨的知识库编译助手。"},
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
            raise ValueError(f"{file_key} 未按预期格式输出词条：\n{output_text}")

        touched_pages: list[str] = []
        for page_type, title, summary, body in matches:
            sub_dir = wiki_dir / ("entities" if page_type == "entity" else "topics")
            sub_dir.mkdir(parents=True, exist_ok=True)
            target_file = sub_dir / f"{sanitize_slug(title)}.md"

            if target_file.exists():
                existing_body = target_file.read_text(encoding="utf-8")
                final_body = merge_existing_page(
                    client=client,
                    model=model,
                    existing_markdown=existing_body,
                    new_draft_markdown=body.strip(),
                    title=title,
                    source_name=file_key,
                    schema_text=schema_text,
                )
            else:
                final_body = body.strip()

            target_file.write_text(final_body + "\n", encoding="utf-8")
            rel_path = target_file.relative_to(wiki_dir).as_posix()
            touched_pages.append(rel_path)
            index_entries[rel_path] = f"- [{title}]({rel_path})：{summary}"

        files_state[file_key] = {
            "sha256": current_hash,
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "pages": touched_pages,
        }
        summary_report["updated"].append(file_key)

    index_lines = ["# LLM Wiki 词条总索引", ""] + sorted(index_entries.values())
    index_path.write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    save_state(state_path, state)
    return summary_report

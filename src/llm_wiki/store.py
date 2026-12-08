import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MAX_SELECTED_PAGES = 5
DEFAULT_MAX_CONTEXT_CHARS = 12000

INDEX_ENTRY_RE = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\)：(.+)$")
SOURCE_TAG_RE = re.compile(r"来源[：:]\s*([^）)\s]+)")
PAGE_RE = re.compile(
    r'<<<PAGE\s+type="(entity|topic)"\s+title="([^"]+)"\s+summary="([^"]+)">>>\s*(.*?)\s*<<<END_PAGE>>>',
    re.DOTALL,
)


def get_client() -> tuple[OpenAI, str]:
    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL")
    model = os.getenv("LLM_MODEL")
    required = {
        "OPENAI_API_KEY": api_key,
        "OPENAI_BASE_URL": base_url,
        "LLM_MODEL": model,
    }
    missing = [name for name, value in required.items() if not value]
    if missing:
        raise RuntimeError("未配置 " + ", ".join(missing))
    return OpenAI(api_key=api_key, base_url=base_url), model


def compute_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(8192), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_state(state_path: Path) -> dict:
    if not state_path.exists():
        return {"files": {}}
    return json.loads(state_path.read_text(encoding="utf-8"))


def save_state(state_path: Path, state: dict) -> None:
    temp_path = state_path.with_name(state_path.name + ".tmp")
    temp_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(temp_path, state_path)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sanitize_slug(name: str) -> str:
    cleaned = re.sub(r'[\\/:*?"<>|]+', "_", name.strip())
    return cleaned or "untitled"


def parse_index_entries(text: str) -> dict[str, str]:
    entries: dict[str, str] = {}
    for raw_line in text.splitlines():
        match = INDEX_ENTRY_RE.match(raw_line.strip())
        if match:
            entries[match.group(2)] = f"- [{match.group(1)}]({match.group(2)})：{match.group(3)}"
    return entries


def load_index_text(wiki_dir: Path) -> str:
    index_path = wiki_dir / "index.md"
    return (
        index_path.read_text(encoding="utf-8") if index_path.exists() else "（当前知识库尚无词条）"
    )


def render_frontmatter(sources: dict[str, str]) -> str:
    lines = ["---", "sources:"]
    lines.extend(f"  {name}: {value}" for name, value in sorted(sources.items()))
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def parse_frontmatter_sources(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    sources: dict[str, str] = {}
    in_sources = False
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if line.strip() == "sources:":
            in_sources = True
            continue
        if in_sources and line.startswith("  ") and ":" in line:
            name, value = line.strip().split(":", 1)
            sources[name.strip()] = value.strip()
    return sources


def strip_frontmatter(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for index in range(1, len(lines)):
            if lines[index].strip() == "---":
                return "\n".join(lines[index + 1 :]).lstrip("\n")
    return text


def extract_source_tags(text: str) -> list[str]:
    names: list[str] = []
    for name in SOURCE_TAG_RE.findall(text):
        if name not in names:
            names.append(name)
    return names


def parse_pages(output_text: str) -> list[tuple[str, str, str, str]]:
    matches = PAGE_RE.findall(output_text)
    if not matches:
        raise ValueError(f"模型未按预期格式输出词条，原始输出：\n{output_text}")
    return matches

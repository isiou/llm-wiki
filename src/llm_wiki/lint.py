import re
from dataclasses import dataclass
from pathlib import Path

from llm_wiki.store import (
    compute_sha256,
    extract_source_tags,
    load_index_text,
    load_state,
    parse_frontmatter_sources,
    parse_index_entries,
    render_frontmatter,
    save_state,
    strip_frontmatter,
    utc_now,
)

LINK_RE = re.compile(r"\[\[([^\]]+)\]\]")


@dataclass(frozen=True)
class Finding:
    level: str
    code: str
    message: str


def wiki_pages(wiki_dir: Path, include_index: bool = False) -> list[Path]:
    pages = sorted(wiki_dir.rglob("*.md"))
    if not include_index:
        pages = [page for page in pages if page.name != "index.md"]
    return pages


def lint_wiki(wiki_dir: Path, state_path: Path) -> list[Finding]:
    findings: list[Finding] = []
    pages = wiki_pages(wiki_dir, include_index=True)
    stems = {page.stem for page in pages}
    entries = parse_index_entries(load_index_text(wiki_dir))
    root = wiki_dir.resolve()
    state = load_state(state_path)
    files_state = state.get("files", {})

    for page in pages:
        rel = page.relative_to(wiki_dir).as_posix()
        text = page.read_text(encoding="utf-8")
        for raw_target in LINK_RE.findall(text):
            target = raw_target.split("|", 1)[0].split("#", 1)[0].strip()
            if target and target not in stems:
                findings.append(Finding("ERROR", "BROKEN_LINK", f"{rel}: [[{raw_target}]]"))
        if rel == "index.md":
            continue
        if rel not in entries:
            findings.append(Finding("WARN", "ORPHAN_PAGE", rel))
        sources = parse_frontmatter_sources(text)
        if not sources:
            findings.append(Finding("ERROR", "PROVENANCE_MISSING", rel))
            continue
        for source_name in sources:
            record = files_state.get(source_name)
            if not record:
                findings.append(Finding("ERROR", "LEDGER_MISSING_SOURCE", f"{rel}: {source_name}"))
            elif rel not in record.get("pages", []):
                findings.append(Finding("ERROR", "LEDGER_PAGE_MISSING", f"{rel}: {source_name}"))

    for rel in entries:
        candidate = (wiki_dir / rel).resolve()
        if root not in candidate.parents or not candidate.is_file():
            findings.append(Finding("ERROR", "INDEX_TARGET_MISSING", rel))
    return findings


def backfill_provenance(wiki_dir: Path, raw_dir: Path, state_path: Path) -> list[Finding]:
    raw_by_name: dict[str, Path] = {}
    for path in sorted(raw_dir.rglob("*")):
        if path.is_file():
            raw_by_name.setdefault(path.name, path)
    state = load_state(state_path)
    files_state: dict = state.setdefault("files", {})
    findings: list[Finding] = []

    for page in wiki_pages(wiki_dir):
        rel = page.relative_to(wiki_dir).as_posix()
        text = page.read_text(encoding="utf-8")
        if parse_frontmatter_sources(text):
            continue
        names = [name for name in extract_source_tags(text) if name in raw_by_name]
        if not names:
            findings.append(Finding("WARN", "SOURCE_UNRESOLVED", rel))
            continue
        sources = {name: compute_sha256(raw_by_name[name]) for name in names}
        page.write_text(render_frontmatter(sources) + strip_frontmatter(text), encoding="utf-8")
        for name, digest in sources.items():
            record = files_state.setdefault(
                name, {"sha256": digest, "updated_at": utc_now(), "pages": []}
            )
            record.setdefault("sha256", digest)
            record.setdefault("updated_at", utc_now())
            page_list = record.setdefault("pages", [])
            if rel not in page_list:
                page_list.append(rel)
        findings.append(Finding("INFO", "PROVENANCE_BACKFILLED", rel))

    save_state(state_path, state)
    return findings

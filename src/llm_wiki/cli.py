import os
from pathlib import Path

import typer
from rich.console import Console
from rich.markdown import Markdown

from llm_wiki.engine import ask_wiki
from llm_wiki.incremental import ingest_incremental
from llm_wiki.lint import backfill_provenance, lint_wiki

app = typer.Typer(help="LLM Wiki CLI")
console = Console()


def resolve_root() -> Path:
    return Path(os.getenv("LLM_WIKI_HOME", Path.cwd())).expanduser().resolve()


def resolve_paths() -> tuple[Path, Path, Path]:
    root = resolve_root()
    return root / "wiki", root / "SCHEMA.md", root / ".wiki_state.json"


def print_report(report: dict[str, list[str]]) -> None:
    console.print(f"更新 {len(report['updated'])} 个文件，跳过 {len(report['skipped'])} 个文件")
    for name in report["updated"]:
        console.print(f"  - {name}")


@app.command()
def ingest(
    file: Path = typer.Argument(..., help="原始文档路径"),
    force: bool = typer.Option(False, "--force", help="忽略哈希重新编译"),
) -> None:
    source = file.expanduser().resolve()
    wiki_dir, schema_path, state_path = resolve_paths()
    report = ingest_incremental(
        source.parent, wiki_dir, schema_path, state_path, force=force, files=[source]
    )
    print_report(report)


@app.command()
def sync(force: bool = typer.Option(False, "--force", help="忽略哈希重新编译")) -> None:
    root = resolve_root()
    wiki_dir, schema_path, state_path = resolve_paths()
    report = ingest_incremental(root / "raw", wiki_dir, schema_path, state_path, force=force)
    print_report(report)


@app.command()
def ask(question: str = typer.Argument(..., help="进行知识库问答")) -> None:
    wiki_dir, _, _ = resolve_paths()
    console.print(Markdown(ask_wiki(question, wiki_dir)))


@app.command()
def lint(fix: bool = typer.Option(False, "--fix", help="从来源标注回填溯源信息")) -> None:
    wiki_dir, _, state_path = resolve_paths()
    if fix:
        for finding in backfill_provenance(wiki_dir, resolve_root() / "raw", state_path):
            console.print(f"[yellow]{finding.code}[/yellow] {finding.message}")
    findings = lint_wiki(wiki_dir, state_path)
    for finding in findings:
        style = "red" if finding.level == "ERROR" else "yellow"
        console.print(f"[{style}]{finding.code}[/{style}] {finding.message}")
    if any(finding.level == "ERROR" for finding in findings):
        raise typer.Exit(1)
    console.print("lint 通过")


if __name__ == "__main__":
    app()

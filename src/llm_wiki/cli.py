# src/llm_wiki/cli.py
from pathlib import Path
import typer
from rich.console import Console
from rich.markdown import Markdown
from llm_wiki.engine import ask_wiki, ingest_document

app = typer.Typer(help="LLM Wiki CLI")
console = Console()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
WIKI_DIR = BASE_DIR / "wiki"
SCHEMA_PATH = BASE_DIR / "SCHEMA.md"


@app.command()
def ingest(file: Path = typer.Argument(..., help="raw/ 目录下的原始文本文件路径")):
    """将原始资料编译写入 Wiki 词条并更新索引"""
    updated = ingest_document(file, WIKI_DIR, SCHEMA_PATH)
    console.print("[bold green]编译完成，已更新词条：[/bold green]")
    for item in updated:
        console.print(f"  - wiki/{item}")


@app.command()
def ask(question: str = typer.Argument(..., help="进行知识库问答")):
    """基于 Wiki 词条进行问答"""
    answer = ask_wiki(question, WIKI_DIR)
    console.print(Markdown(answer))


if __name__ == "__main__":
    app()

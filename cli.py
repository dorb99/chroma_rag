from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

import config
from src.ai_client import chat as basic_chat, chat_with_retry

app = typer.Typer(help="AI RAG CLI — chat, ingest documents, search, and ask questions.")
console = Console()


# ---------------------------------------------------------------------------
# Lessons 1-2: Chat
# ---------------------------------------------------------------------------

@app.command()
def chat():
    """Interactive AI chat with conversation history and resilient API calls."""
    console.print(
        Panel(
            "Interactive AI Chat — type your messages below.\n"
            "Type [bold]quit[/bold] or [bold]exit[/bold] to end the session.",
            title="AI Chat",
            border_style="blue",
        )
    )

    history: list[dict] = []

    while True:
        user_input = console.input("\n[bold blue]You:[/bold blue] ").strip()

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            console.print("\n[dim]Session ended.[/dim]\n")
            break

        history.append({"role": "user", "content": user_input})

        messages = [
            {"role": "system", "content": config.CHAT_SYSTEM_PROMPT},
            *history,
        ]

        try:
            with console.status("[bold]Thinking...[/bold]"):
                # reply = basic_chat(messages)
                reply = chat_with_retry(messages)
        except Exception:
            console.print("[red]AI service temporarily unavailable. Please try again.[/red]")
            history.pop()
            continue

        history.append({"role": "assistant", "content": reply})
        console.print(f"\n[bold green]AI:[/bold green] {reply}")


# ---------------------------------------------------------------------------
# Lesson 4: Ingest
# ---------------------------------------------------------------------------

@app.command()
def ingest(
    directory: str = typer.Option("./documents", help="Path to the documents folder"),
):
    """Load markdown files, chunk them, embed, and store in ChromaDB."""
    from src.chunker import chunk_document
    from src.vector_store import add_documents

    doc_dir = Path(directory)
    if not doc_dir.exists():
        console.print(f"[red]Directory not found: {directory}[/red]")
        raise typer.Exit(1)

    md_files = list(doc_dir.glob("*.md"))
    if not md_files:
        console.print(f"[yellow]No .md files found in {directory}[/yellow]")
        raise typer.Exit(1)

    console.print(f"\n[bold]Ingesting {len(md_files)} files from {directory}[/bold]\n")

    all_chunks = []
    all_metadatas = []
    all_ids = []

    for file_path in md_files:
        text = file_path.read_text(encoding="utf-8")
        source = file_path.name

        chunked = chunk_document(text, source=source)

        for chunk_data in chunked:
            chunk_id = f"{source}_{chunk_data['metadata']['chunk_index']}"
            all_chunks.append(chunk_data["text"])
            all_metadatas.append(chunk_data["metadata"])
            all_ids.append(chunk_id)

        console.print(f"  [green]✓[/green] {source} → {len(chunked)} chunks")

    add_documents(
        documents=all_chunks,
        metadatas=all_metadatas,
        ids=all_ids,
    )

    console.print(f"\n[bold green]Done![/bold green] Stored {len(all_chunks)} chunks in ChromaDB.\n")


# ---------------------------------------------------------------------------
# Lesson 4: Search
# ---------------------------------------------------------------------------

@app.command()
def search(
    query: str = typer.Argument(help="Search query"),
    top_k: int = typer.Option(config.DEFAULT_TOP_K, "--top-k", "-k", help="Number of results"),
    source: str = typer.Option(None, "--source", "-s", help="Filter by source file"),
):
    """Retrieval-only — embed query, search ChromaDB, display ranked results."""
    from src.vector_store import query_collection

    where_filter = {"source": source} if source else None

    results = query_collection(
        query_text=query,
        n_results=top_k,
        where_filter=where_filter,
    )

    table = Table(title=f"Search results for: \"{query}\"")
    table.add_column("#", style="bold", width=3)
    table.add_column("Score", width=8)
    table.add_column("Source", width=20)
    table.add_column("Chunk", ratio=1)

    for i, (doc, dist, meta) in enumerate(
        zip(results["documents"], results["distances"], results["metadatas"]),
        start=1,
    ):
        score = f"{1 - dist:.4f}" if dist <= 1 else f"{dist:.4f}"
        preview = doc[:120].replace("\n", " ") + ("..." if len(doc) > 120 else "")
        source_name = meta.get("source", "?")
        table.add_row(str(i), score, source_name, preview)

    console.print()
    console.print(table)
    console.print()


# ---------------------------------------------------------------------------
# Lesson 4: Ask (full RAG)
# ---------------------------------------------------------------------------

@app.command()
def ask(
    question: str = typer.Argument(help="Question to answer"),
    top_k: int = typer.Option(config.DEFAULT_TOP_K, "--top-k", "-k", help="Number of chunks to retrieve"),
    source: str = typer.Option(None, "--source", "-s", help="Filter by source file"),
    debug: bool = typer.Option(False, "--debug", "-d", help="Show retrieval details"),
):
    """Full RAG — retrieve relevant chunks and generate an answer."""
    from src.rag_pipeline import answer_question

    where_filter = {"source": source} if source else None

    with console.status("[bold]Thinking...[/bold]"):
        result = answer_question(
            question=question,
            n_results=top_k,
            where_filter=where_filter,
            debug=debug,
        )

    console.print()
    console.print(Panel(result["answer"], title="Answer", border_style="green"))

    sources_used = set(m.get("source", "?") for m in result["sources"])
    console.print(f"\n[dim]Sources: {', '.join(sources_used)}[/dim]")

    if debug and "retrieval_details" in result:
        console.print("\n[bold]Retrieval Details:[/bold]")
        for i, detail in enumerate(result["retrieval_details"], start=1):
            console.print(f"\n  [bold]#{i}[/bold] distance={detail['distance']:.4f}  source={detail['metadata'].get('source', '?')}")
            console.print(f"  [dim]{detail['chunk_preview']}[/dim]")

    console.print()


# ---------------------------------------------------------------------------
# Utility: Info
# ---------------------------------------------------------------------------

@app.command()
def info():
    """Show collection info (document count)."""
    from src.vector_store import get_collection_info

    info_data = get_collection_info()
    console.print(f"\nCollection: [bold]{info_data['name']}[/bold]")
    console.print(f"Documents:  {info_data['count']}\n")


if __name__ == "__main__":
    app()

# Building Excellent Python CLIs with Typer + Rich

This guide explains how Typer and Rich complement each other:

- **Typer** handles command structure, parsing, and help.
- **Rich** handles presentation, readability, and runtime feedback.

Together, they form a powerful pattern for educational and production CLI tools.

---

## Mental Model

Think of a CLI app as two layers:

1. **Behavior layer (Typer)**  
   Defines what users can run and what parameters are accepted.
2. **UX layer (Rich)**  
   Defines what users see and how understandable it feels.

If Typer is the "API contract" of your CLI, Rich is the "UI" of your CLI.

---

## Practical Architecture Pattern

For maintainable codebases:

- `cli.py` (Typer): command definitions and input parameters
- service modules (`rag_pipeline.py`, `vector_store.py`, etc.): business logic
- Rich output in `cli.py`: rendering final/interactive output to user

Benefits:

- testable logic in separate modules
- stable command interface
- better student/user experience without mixing heavy output code into core logic

---

## Example: Retrieval Command Pattern

### Typer receives input

- argument: `question: str`
- options: `--top-k`, `--source`, `--debug`

### Business logic runs

- call retrieval/generation pipeline

### Rich renders output

- spinner while waiting
- answer in panel
- optional debug details

This is exactly the pattern used by your `ask` command.

---

## Design Rules for Student-Friendly CLIs

1. **Command names should be verbs**: `ingest`, `search`, `ask`, `info`.
2. **Help text must explain intent**: every argument/option should have `help=`.
3. **Always provide progress feedback**: use status spinner for slow tasks.
4. **Use table output for ranked data**: score + source + snippet.
5. **Separate fatal vs non-fatal errors clearly**:
   - fatal: exit with code `1`
   - recoverable: show message and continue (for interactive loops)

---

## Why This Pair Works Well for RAG

RAG apps naturally have:

- multiple workflows (ingest/search/ask)
- optional tuning parameters (`top_k`, filters, debug mode)
- outputs that benefit from structure (ranked chunks, source lists, confidence clues)

Typer handles workflow commands and parameters cleanly, while Rich makes retrieval context readable.

---

## "Before/After" Pedagogical Value

Without Rich:

- plain text output, hard to scan
- unclear distinction between answers, metadata, and errors

With Rich:

- clearly separated answer block (`Panel`)
- retrieval tables with rank/score/source
- obvious progress spinner during model calls

Students can more easily reason about what the system is doing internally.

---

## Minimal Integration Template

```python
import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

app = typer.Typer(help="Teaching CLI")
console = Console()

@app.command()
def search(query: str, top_k: int = typer.Option(5, "--top-k", "-k")):
    with console.status("Searching..."):
        results = [("0.91", "doc1.md", "Preview text...")]

    table = Table(title=f'Results for "{query}"')
    table.add_column("#")
    table.add_column("Score")
    table.add_column("Source")
    table.add_column("Preview")
    for i, (score, source, preview) in enumerate(results, start=1):
        table.add_row(str(i), score, source, preview)
    console.print(table)

@app.command()
def ask(question: str):
    with console.status("Thinking..."):
        answer = "Example answer."
    console.print(Panel(answer, title="Answer", border_style="green"))

if __name__ == "__main__":
    app()
```

---

## Mapping to Your Current Project

Your code already follows best practices:

- Typer commands for each RAG stage
- explicit arguments/options and defaults
- Rich panel/table/status primitives
- resilient interactive loop in chat mode

To expand teaching value further, students can compare:

- retrieval-only (`search`) vs full generation (`ask`)
- non-debug vs debug mode output
- source filter (`--source`) effects on results

---

## Classroom Exercises

1. Add `--format json` option and render with Rich `print_json`.
2. Add `--no-color` option and discuss accessibility/logging implications.
3. Add command groups (e.g., `docs ingest`, `docs list`, `qa ask`) using Typer command trees.
4. Add "confidence band" coloring based on retrieval distance.

---

## Official Documentation Sources

- Typer Home: <https://typer.tiangolo.com/>
- Typer Commands: <https://typer.tiangolo.com/tutorial/commands/>
- Typer Options: <https://typer.tiangolo.com/tutorial/commands/options/>
- Rich Introduction: <https://rich.readthedocs.io/en/stable/introduction.html>
- Rich Console: <https://rich.readthedocs.io/en/stable/console.html>
- Rich Tables: <https://rich.readthedocs.io/en/latest/tables.html>

This document synthesizes official documentation into a RAG-teaching-specific implementation guide.

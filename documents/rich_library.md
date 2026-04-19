# Rich Library: Complete Guide for Better CLI Output

Rich is a Python library for rendering styled and structured output in terminals:

- colors and text styles
- tables
- panels
- syntax highlighting
- status spinners and progress displays

In this project, Rich is the presentation layer for your Typer CLI.

---

## What Rich Solves

Default terminal output can be hard to scan. Rich improves readability and user experience:

- clearer sections
- visual feedback while waiting
- structured results for ranked/search output

For teaching, this means students see data in a format that is easier to understand.

---

## Core Object: `Console`

Most apps create one shared `Console` instance:

```python
from rich.console import Console

console = Console()
```

Use it to print all rich content:

```python
console.print("[bold green]Success[/bold green]")
```

Rich markup tags (`[bold]`, `[red]`, `[dim]`, etc.) are supported in strings.

---

## `Panel`: Framed Messages

Use `Panel` for important outputs (welcome text, final answer blocks, alerts).

```python
from rich.panel import Panel

console.print(Panel("Hello CLI user!", title="Greeting", border_style="blue"))
```

Why it helps: students can quickly detect major sections vs normal lines.

---

## `Table`: Structured Results

Use `Table` when showing rankings, comparisons, or grouped values.

```python
from rich.table import Table

table = Table(title="Search Results")
table.add_column("#", style="bold", width=3)
table.add_column("Score", justify="right")
table.add_column("Source")
table.add_column("Preview")
table.add_row("1", "0.9123", "web_security.md", "SQL injection is...")
console.print(table)
```

Rich auto-calculates widths and wraps content.

---

## `status()`: Spinner During Work

Use a status spinner around slow operations (LLM calls, embedding generation, DB operations):

```python
with console.status("[bold]Thinking...[/bold]"):
    result = call_ai()
```

This improves user trust because the app visibly indicates progress.

---

## Other Useful Rich Features

- `console.log(...)` for timestamped, debug-friendly logs
- `console.input(...)` for styled prompts
- `console.rule(...)` to separate sections
- `print_json()` for readable JSON output

---

## Rich in This Project

Your `cli.py` uses Rich very effectively:

- **Interactive chat UX**:
  - welcome instructions inside `Panel`
  - styled speaker labels (`You`, `AI`)
  - spinner while model responds (`console.status`)
- **Retrieval-only search UX**:
  - search results shown as a `Table` with rank, score, source, and chunk preview
- **Full RAG answer UX**:
  - final answer in a green `Panel`
  - optional debug retrieval details with readable styles

This is exactly the kind of terminal design that makes a teaching CLI feel professional.

---

## Terminal/Environment Considerations

Rich auto-detects terminal capabilities. In non-interactive environments (e.g., redirected output), it may reduce/remove animations and styles.

Relevant environment variables in official docs include:

- `NO_COLOR` (disable color)
- `FORCE_COLOR` (force color when possible)
- `TERM` (terminal behavior baseline)

This matters when students run commands in different shells or CI contexts.

---

## Teaching Notes (for students)

Recommended learning path:

1. Print styled text with `console.print`.
2. Add a `Panel` for key output.
3. Convert plain search results to a `Table`.
4. Add `console.status` around slow calls.
5. Compare plain-output UX vs Rich UX.

This demonstrates that CLI UX is part of software quality.

---

## Official Documentation Sources

- Rich Introduction: <https://rich.readthedocs.io/en/stable/introduction.html>
- Console API: <https://rich.readthedocs.io/en/stable/console.html>
- Tables: <https://rich.readthedocs.io/en/latest/tables.html>
- Rich Home: <https://rich.readthedocs.io/en/stable/>

All material in this file is based on the official Rich docs and adapted into a teaching-oriented reference.

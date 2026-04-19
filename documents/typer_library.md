# Typer Library: Complete Guide for Building Python CLIs

Typer is a Python library for building command-line interfaces (CLIs) using standard Python type hints.  
It is designed to be easy for developers to write and easy for users to run.

In this project, Typer is the framework that powers `cli.py`.

---

## What Typer Is

Typer lets you define CLI commands as normal Python functions:

- function names become command names
- function parameters become arguments/options
- type hints (`str`, `int`, `bool`, `Path`, etc.) drive parsing and validation
- help pages are generated automatically

Typer is built on top of Click and uses Rich for styled error/help output in modern versions.

---

## Why Typer Is Popular

1. **Low boilerplate**: Write normal functions, add decorators.
2. **Type-driven parsing**: `int` options are parsed as integers, booleans become flags, etc.
3. **Great UX by default**: Automatic `--help`, clear errors, shell completion support.
4. **Scales well**: Start with one command, grow into a multi-command app.

---

## Core Concepts

## 1) `typer.run()` for single-command apps

Use this when the script has one main function:

```python
import typer

def main(name: str):
    print(f"Hello {name}")

if __name__ == "__main__":
    typer.run(main)
```

`name` is a required positional argument.

## 2) `Typer()` app for multiple commands

Use this for subcommands like `chat`, `search`, `ask`:

```python
import typer

app = typer.Typer()

@app.command()
def hello(name: str):
    print(f"Hello {name}")

@app.command()
def goodbye(name: str, formal: bool = False):
    if formal:
        print(f"Goodbye Ms. {name}.")
    else:
        print(f"Bye {name}!")

if __name__ == "__main__":
    app()
```

---

## Arguments vs Options

### Arguments (positional)

Arguments are required by default and passed by position.

```python
def search(query: str):
    ...
```

CLI usage:

```bash
python cli.py search "sql injection"
```

### Options (flags / named values)

Options are named values with `--name` and often defaults.

```python
def search(
    query: str,
    top_k: int = typer.Option(5, "--top-k", "-k"),
):
    ...
```

CLI usage:

```bash
python cli.py search "sql injection" --top-k 8
python cli.py search "sql injection" -k 8
```

---

## Booleans and Flags

A `bool` option becomes a flag pair in help output (for example `--formal/--no-formal` depending on declaration pattern).

```python
def run(debug: bool = typer.Option(False, "--debug", "-d")):
    ...
```

CLI usage:

```bash
python cli.py ask "What is XSS?" --debug
```

---

## Help Text and Documentation

Typer generates help from:

- function names
- function docstrings
- `help=` on `Typer`, `Option`, and `Argument`

This makes docs maintainable because code and help stay aligned.

---

## Error Handling and Exits

For expected CLI errors (bad path, missing files), Typer style is to print message and exit with code:

```python
raise typer.Exit(1)
```

This is exactly what your project does in the `ingest` command when no document directory/files are found.

---

## Shell Completion

Typer supports auto-completion for shells (Bash, Zsh, Fish, PowerShell) when configured.

This is useful for teaching because students discover commands and flags by pressing tab.

---

## Typer in This Project

`cli.py` uses Typer as a multi-command app:

- `chat`
- `ingest`
- `search`
- `ask`
- `info`

Examples from your codebase:

- positional input with `typer.Argument(...)` for search/ask queries
- optional flags with `typer.Option(...)` for `--top-k`, `--source`, `--debug`
- clean failures with `typer.Exit(1)`

This is an excellent teaching structure because each command maps to a RAG lifecycle step.

---

## Teaching Notes (for students)

When introducing Typer:

1. Start with one command and one argument.
2. Add one option with default value.
3. Add a boolean debug flag.
4. Split into subcommands.
5. Show `--help` at each stage.

This progression helps students understand CLI design, not just syntax.

---

## Common Mistakes

- Treating options as positional arguments (ordering/usage confusion)
- Forgetting to add meaningful `help=` text
- Not validating file paths before running expensive logic
- Building too many commands without a coherent naming scheme

---

## Official Documentation Sources

- Typer Home: <https://typer.tiangolo.com/>
- Commands (subcommands): <https://typer.tiangolo.com/tutorial/commands/>
- Arguments: <https://typer.tiangolo.com/tutorial/arguments/>
- Command Arguments: <https://typer.tiangolo.com/tutorial/commands/arguments/>
- Command Options: <https://typer.tiangolo.com/tutorial/commands/options/>

All examples and concepts in this file are aligned with the official Typer docs and adapted for classroom use.

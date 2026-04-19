# RAG Teaching Project

A clean, modular project for learning Retrieval-Augmented Generation (RAG) with Python, OpenAI, and ChromaDB. All interaction happens through a single Typer CLI.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your OpenAI API key
```

## Module → Lesson Map

| Module | Lesson | Purpose |
|--------|--------|---------|
| `config.py` | All | Central settings (API keys, models, defaults) |
| `ai_client.py` | 1-2 | LLM chat with retry, backoff, structured logging |
| `cli.py` | 1-2 → 5 | Single CLI entry point — grows each lesson |
| `embeddings.py` | 3 | OpenAI embedding generation (resilient) |
| `manual_search.py` | 3 | NumPy cosine similarity — educational |
| `vector_store.py` | 3-5 | ChromaDB wrapper (add, query, filter) |
| `chunker.py` | 4-5 | Document chunking with overlap |
| `prompt_builder.py` | 4 | RAG prompt assembly |
| `rag_pipeline.py` | 4 | Retrieve → prompt → generate |
| `query_expansion.py` | 5 (extra) | LLM query rewriting |
| `eval/` | 5 (extra) | Retrieval hit-rate evaluation |

## CLI Commands

### Chat (Lessons 1-2)

```bash
python cli.py chat
```

Interactive conversation with the AI. Demonstrates system prompts, chat history, and the resilient client (retry, backoff, structured logging).

### Ingest Documents (Lesson 4)

```bash
python cli.py ingest
python cli.py ingest --directory ./my_docs
```

### Search (Lesson 4)

```bash
python cli.py search "What is SQL injection?"
python cli.py search "python loops" --top-k 6
python cli.py search "HTTPS" --source web_security.md
```

### Ask — Full RAG (Lesson 4)

```bash
python cli.py ask "How do for loops work in Python?"
python cli.py ask "What is HTTPS?" --debug
python cli.py ask "How do Typer options work?" --source typer_library.md
```

### Collection Info

```bash
python cli.py info
```

### Manual Search Demo (Lesson 3)

```bash
python manual_search.py
```

### Retrieval Evaluation (Lesson 5 — extra)

```bash
python eval/run_eval.py
```

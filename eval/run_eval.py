"""
Retrieval Evaluation — EXTRA/BONUS module.

Runs a set of test queries against the vector store and checks whether
the expected source documents appear in the top-k results.
Outputs a hit-rate report.
"""

import json
import sys
from pathlib import Path

from rich.console import Console
from rich.table import Table

# Ensure project root is importable when running from eval/ directly.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import config
from src.vector_store import query_collection

console = Console()

EVAL_DATASET = Path(__file__).parent / "dataset.json"


def load_dataset() -> list[dict]:
    with open(EVAL_DATASET, "r", encoding="utf-8") as f:
        return json.load(f)


def evaluate(top_k: int = None) -> dict:
    """Run all eval queries and compute hit rate."""
    top_k = top_k or config.DEFAULT_TOP_K
    dataset = load_dataset()

    hits = 0
    total = len(dataset)
    details = []

    for item in dataset:
        question = item["question"]
        expected = set(item["expected_sources"])

        results = query_collection(query_text=question, n_results=top_k)
        retrieved_sources = set(m.get("source", "") for m in results["metadatas"])

        is_hit = bool(expected & retrieved_sources)
        if is_hit:
            hits += 1

        details.append({
            "question": question,
            "expected": list(expected),
            "retrieved": list(retrieved_sources),
            "hit": is_hit,
            "top_distance": results["distances"][0] if results["distances"] else None,
        })

    return {
        "hit_rate": hits / total if total > 0 else 0,
        "hits": hits,
        "total": total,
        "top_k": top_k,
        "details": details,
    }


def print_report(report: dict) -> None:
    console.print(f"\n[bold]Retrieval Evaluation Report[/bold]")
    console.print(f"top_k = {report['top_k']}  |  hit rate = {report['hit_rate']:.0%} ({report['hits']}/{report['total']})\n")

    table = Table()
    table.add_column("Question", ratio=2)
    table.add_column("Expected", ratio=1)
    table.add_column("Retrieved", ratio=1)
    table.add_column("Hit", width=5)

    for d in report["details"]:
        hit_str = "[green]✓[/green]" if d["hit"] else "[red]✗[/red]"
        table.add_row(
            d["question"],
            ", ".join(d["expected"]),
            ", ".join(d["retrieved"]),
            hit_str,
        )

    console.print(table)
    console.print()


if __name__ == "__main__":
    report = evaluate()
    print_report(report)

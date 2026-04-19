"""
Query Expansion — EXTRA/BONUS module.

Uses an LLM to rewrite the user's question into a better search query.
This can improve retrieval when the user's phrasing doesn't match
the vocabulary in the stored documents.
"""

from .ai_client import chat_with_retry

EXPANSION_PROMPT = (
    "You are a search query optimizer. Given a user question, rewrite it as a "
    "better search query that will find relevant documents in a knowledge base. "
    "Return ONLY the rewritten query, nothing else. Keep it concise."
)


def expand_query(question: str) -> str:
    """Rewrite a user question into a more effective search query."""
    messages = [
        {"role": "system", "content": EXPANSION_PROMPT},
        {"role": "user", "content": question},
    ]
    return chat_with_retry(messages, temperature=0.0)


if __name__ == "__main__":
    test_questions = [
        "How do I make my website safe?",
        "What's the cloud?",
        "Tell me about loops",
    ]

    for q in test_questions:
        expanded = expand_query(q)
        print(f"  Original: {q}")
        print(f"  Expanded: {expanded}\n")

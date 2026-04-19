import config


def build_rag_prompt(
    context_chunks: list[str],
    user_question: str,
    system_prompt: str = None,
) -> list[dict]:
    """
    Assemble the three-part RAG prompt: system + context + question.
    Returns a list of messages ready for the chat completion API.
    """
    system_prompt = system_prompt or config.RAG_SYSTEM_PROMPT

    context_block = "\n\n---\n\n".join(context_chunks)

    return [
        {
            "role": "system",
            "content": system_prompt,
        },
        {
            "role": "user",
            "content": (
                f"Context documents:\n\n{context_block}\n\n"
                f"---\n\n"
                f"Question: {user_question}"
            ),
        },
    ]

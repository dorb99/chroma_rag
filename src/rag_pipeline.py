import logging

import config
from .vector_store import query_collection
from .prompt_builder import build_rag_prompt
from .ai_client import chat_with_retry

logger = logging.getLogger("rag_pipeline")


def answer_question(
    question: str,
    n_results: int = None,
    where_filter: dict = None,
    debug: bool = False,
) -> dict:
    """
    Full RAG pipeline: retrieve → build prompt → generate answer.

    Returns a dict with the answer and retrieval metadata.
    """
    n_results = n_results or config.DEFAULT_TOP_K

    results = query_collection(
        query_text=question,
        n_results=n_results,
        where_filter=where_filter,
    )

    context_chunks = results["documents"]
    messages = build_rag_prompt(context_chunks, question)
    answer = chat_with_retry(messages)

    response = {
        "answer": answer,
        "sources": results["metadatas"],
    }

    if debug:
        response["retrieval_details"] = [
            {
                "chunk_preview": doc[:150] + "..." if len(doc) > 150 else doc,
                "distance": dist,
                "metadata": meta,
            }
            for doc, dist, meta in zip(
                results["documents"],
                results["distances"],
                results["metadatas"],
            )
        ]

    logger.info(
        "RAG pipeline completed",
        extra={"extra": {
            "question_preview": question[:80],
            "chunks_retrieved": len(context_chunks),
            "has_filter": where_filter is not None,
        }},
    )

    return response

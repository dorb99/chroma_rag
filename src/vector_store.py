import logging

import chromadb

import config
from .embeddings import get_embedding, get_embeddings_batch

logger = logging.getLogger("vector_store")


def get_client() -> chromadb.ClientAPI:
    # return chromadb.EphemeralClient()
    return chromadb.PersistentClient(path=config.CHROMA_PERSIST_DIR)


def get_or_create_collection(name: str = None) -> chromadb.Collection:
    """Get or create a ChromaDB collection."""
    name = name or config.COLLECTION_NAME
    client = get_client()
    return client.get_or_create_collection(name=name)


def add_documents(
    documents: list[str],
    metadatas: list[dict] = None,
    ids: list[str] = None,
    collection_name: str = None,
) -> None:
    """Embed documents and add them to the collection."""
    collection = get_or_create_collection(collection_name)

    if ids is None:
        existing_count = collection.count()
        ids = [f"doc_{existing_count + i}" for i in range(len(documents))]

    embeddings = get_embeddings_batch(documents)

    collection.add(
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids,
    )

    logger.info(
        f"Added {len(documents)} documents to collection",
        extra={"extra": {
            "collection": collection.name,
            "document_count": len(documents),
        }},
    )


def query_collection(
    query_text: str,
    n_results: int = None,
    where_filter: dict = None,
    collection_name: str = None,
) -> dict:
    """
    Query the collection with a text string.
    Returns dict with keys: documents, distances, metadatas, ids.
    """
    n_results = n_results or config.DEFAULT_TOP_K
    collection = get_or_create_collection(collection_name)

    query_embedding = get_embedding(query_text)

    query_params = {
        "query_embeddings": [query_embedding],
        "n_results": n_results,
    }
    if where_filter:
        query_params["where"] = where_filter

    results = collection.query(**query_params)

    logger.info(
        f"Query returned {len(results['documents'][0])} results",
        extra={"extra": {
            "collection": collection.name,
            "query_preview": query_text[:80],
            "n_results": n_results,
            "has_filter": where_filter is not None,
        }},
    )

    return {
        "documents": results["documents"][0],
        "distances": results["distances"][0],
        "metadatas": results["metadatas"][0],
        "ids": results["ids"][0],
    }


def get_collection_info(collection_name: str = None) -> dict:
    """Return basic info about a collection."""
    collection = get_or_create_collection(collection_name)
    return {
        "name": collection.name,
        "count": collection.count(),
    }


def delete_collection(collection_name: str = None) -> None:
    """Delete a collection entirely."""
    name = collection_name or config.COLLECTION_NAME
    client = get_client()
    client.delete_collection(name=name)
    logger.info(f"Deleted collection: {name}")

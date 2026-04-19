import time
import random
import logging

import openai

import config

logger = logging.getLogger("embeddings")

client = openai.OpenAI(
    api_key=config.OPENAI_API_KEY,
    timeout=config.REQUEST_TIMEOUT,
)


def get_embedding(text: str) -> list[float]:
    """Generate an embedding for a single text using the resilient pattern."""
    return get_embeddings_batch([text])[0]


def get_embeddings_batch(texts: list[str]) -> list[list[float]]:
    """Generate embeddings for multiple texts with retry and backoff."""
    for attempt in range(1, config.MAX_RETRIES + 1):
        try:
            response = client.embeddings.create(
                input=texts,
                model=config.EMBEDDING_MODEL,
            )

            logger.info(
                f"Embedding request succeeded ({len(texts)} texts)",
                extra={"extra": {
                    "request_type": "embedding",
                    "attempt": attempt,
                    "model": config.EMBEDDING_MODEL,
                    "text_count": len(texts),
                    "status": "success",
                }},
            )
            return [item.embedding for item in response.data]

        except openai.RateLimitError:
            wait = _backoff_delay(attempt)
            logger.warning(
                f"Embedding rate limit hit, backing off {wait:.1f}s",
                extra={"extra": {
                    "request_type": "embedding",
                    "error_type": "RateLimitError",
                    "attempt": attempt,
                }},
            )
            if attempt == config.MAX_RETRIES:
                raise
            time.sleep(wait)

        except openai.APITimeoutError:
            wait = _backoff_delay(attempt)
            logger.warning(
                f"Embedding request timed out, retrying in {wait:.1f}s",
                extra={"extra": {
                    "request_type": "embedding",
                    "error_type": "APITimeoutError",
                    "attempt": attempt,
                }},
            )
            if attempt == config.MAX_RETRIES:
                raise
            time.sleep(wait)

        except openai.APIConnectionError:
            wait = _backoff_delay(attempt)
            logger.warning(
                f"Embedding connection error, retrying in {wait:.1f}s",
                extra={"extra": {
                    "request_type": "embedding",
                    "error_type": "APIConnectionError",
                    "attempt": attempt,
                }},
            )
            if attempt == config.MAX_RETRIES:
                raise
            time.sleep(wait)

        except openai.APIStatusError as e:
            logger.error(
                f"Embedding API error: {e.status_code}",
                extra={"extra": {
                    "request_type": "embedding",
                    "error_type": "APIStatusError",
                    "status_code": e.status_code,
                    "attempt": attempt,
                }},
            )
            raise


def _backoff_delay(attempt: int) -> float:
    base = 2 ** attempt
    jitter = random.uniform(0, 1)
    return base + jitter

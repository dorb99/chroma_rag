import time
import random
import logging
import json

import openai

import config

logger = logging.getLogger("ai_client")


class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_data = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "module": record.module,
            "message": record.getMessage(),
        }
        if hasattr(record, "extra"):
            log_data.update(record.extra)
        return json.dumps(log_data)


def setup_logging():
    handler = logging.StreamHandler()
    handler.setFormatter(JSONFormatter())
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)


setup_logging()

client = openai.OpenAI(
    api_key=config.OPENAI_API_KEY,
    timeout=config.REQUEST_TIMEOUT,
)


def chat(messages: list[dict], temperature: float = None) -> str:
    """Single chat completion call — no retry logic."""
    temperature = temperature if temperature is not None else config.TEMPERATURE
    response = client.chat.completions.create(
        model=config.LLM_MODEL,
        messages=messages,  
        temperature=temperature,
    )
    return response.choices[0].message.content


def chat_with_retry(
    messages: list[dict],
    temperature: float = None,
    max_retries: int = None,
) -> str:
    """Chat completion with retry, exponential backoff, and structured logging."""
    max_retries = max_retries if max_retries is not None else config.MAX_RETRIES

    for attempt in range(1, max_retries + 1):
        try:
            result = chat(messages, temperature)

            logger.info(
                "Chat completion succeeded",
                extra={"extra": {
                    "request_type": "chat_completion",
                    "attempt": attempt,
                    "model": config.LLM_MODEL,
                    "status": "success",
                }},
            )
            return result

        except openai.RateLimitError as e:
            wait = _backoff_delay(attempt)
            logger.warning(
                f"Rate limit hit, backing off {wait:.1f}s",
                extra={"extra": {
                    "request_type": "chat_completion",
                    "error_type": "RateLimitError",
                    "attempt": attempt,
                    "retry_after_seconds": round(wait, 2),
                }},
            )
            if attempt == max_retries:
                raise
            time.sleep(wait)

        except openai.APITimeoutError as e:
            wait = _backoff_delay(attempt)
            logger.warning(
                f"Request timed out, retrying in {wait:.1f}s",
                extra={"extra": {
                    "request_type": "chat_completion",
                    "error_type": "APITimeoutError",
                    "attempt": attempt,
                    "retry_after_seconds": round(wait, 2),
                }},
            )
            if attempt == max_retries:
                raise
            time.sleep(wait)

        except openai.APIConnectionError as e:
            wait = _backoff_delay(attempt)
            logger.warning(
                f"Connection error, retrying in {wait:.1f}s",
                extra={"extra": {
                    "request_type": "chat_completion",
                    "error_type": "APIConnectionError",
                    "attempt": attempt,
                    "retry_after_seconds": round(wait, 2),
                }},
            )
            if attempt == max_retries:
                raise
            time.sleep(wait)

        except openai.APIStatusError as e:
            logger.error(
                f"API error: {e.status_code}",
                extra={"extra": {
                    "request_type": "chat_completion",
                    "error_type": "APIStatusError",
                    "status_code": e.status_code,
                    "attempt": attempt,
                }},
            )
            raise


def _backoff_delay(attempt: int) -> float:
    """Exponential backoff with jitter: 2^attempt + random jitter."""
    base = 2 ** attempt
    jitter = random.uniform(0, 1)
    return base + jitter

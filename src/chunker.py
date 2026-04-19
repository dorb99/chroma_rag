import re

import config

_ATX_HEADER = re.compile(r"^(#{1,6}\s+.+)$", re.MULTILINE)


def _normalize_newlines(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def chunk_text(
    text: str,
    chunk_size: int = None,
    overlap: int = None,
) -> list[str]:
    """
    Split text into fixed-size chunks with configurable overlap.

    Args:
        text: The full document text to split.
        chunk_size: Number of characters per chunk (default from config).
        overlap: Number of overlapping characters between consecutive chunks.
    """
    text = _normalize_newlines(text)
    chunk_size = chunk_size or config.CHUNK_SIZE
    overlap = overlap or config.CHUNK_OVERLAP

    if overlap >= chunk_size:
        raise ValueError(f"Overlap ({overlap}) must be smaller than chunk_size ({chunk_size})")

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap

    return chunks


def _markdown_sections(text: str) -> list[str]:
    """
    Split markdown on ATX heading lines (# through ######).
    Preamble before the first heading is returned as its own section when non-empty.
    """
    text = _normalize_newlines(text)
    matches = list(_ATX_HEADER.finditer(text))
    if not matches:
        stripped = text.strip()
        return [stripped] if stripped else []

    sections: list[str] = []
    first = matches[0].start()
    if first > 0:
        lead = text[:first].strip()
        if lead:
            sections.append(lead)

    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        part = text[start:end].strip()
        if part:
            sections.append(part)

    return sections


def chunk_text_markdown(
    text: str,
    chunk_size: int = None,
    overlap: int = None,
) -> list[str]:
    """
    Split on markdown headings; oversized sections use fixed-size chunk_text.
    """
    chunk_size = chunk_size or config.CHUNK_SIZE
    overlap = overlap or config.CHUNK_OVERLAP

    out: list[str] = []
    for section in _markdown_sections(text):
        if len(section) <= chunk_size:
            out.append(section)
        else:
            out.extend(chunk_text(section, chunk_size, overlap))
    return out


def chunk_document(
    text: str,
    source: str,
    chunk_size: int = None,
    overlap: int = None,
) -> list[dict]:
    """
    Chunk a document and return a list of dicts with text + metadata.
    Each chunk carries its source file name and position index.
    """
    strategy = getattr(config, "CHUNK_STRATEGY", "size")
    if strategy == "markdown":
        chunks = chunk_text_markdown(text, chunk_size, overlap)
    elif strategy == "size":
        chunks = chunk_text(text, chunk_size, overlap)
    else:
        raise ValueError(
            f"Unknown CHUNK_STRATEGY {strategy!r}; expected 'size' or 'markdown'."
        )

    return [
        {
            "text": chunk,
            "metadata": {
                "source": source,
                "chunk_index": i,
                "total_chunks": len(chunks),
            },
        }
        for i, chunk in enumerate(chunks)
    ]

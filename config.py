import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# --- Model settings ---
LLM_MODEL = "gpt-4o-mini"
EMBEDDING_MODEL = "text-embedding-3-small"
TEMPERATURE = 0.3

# --- Retry / resilience ---
MAX_RETRIES = 3
REQUEST_TIMEOUT = 30

# --- Chunking ---
# "size" — fixed character windows (CHUNK_SIZE / CHUNK_OVERLAP).
# "markdown" — split on ATX headings (# .. ######); sections longer than CHUNK_SIZE
# are subdivided with the same size/overlap rules.
CHUNK_STRATEGY = "markdown"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# --- Retrieval ---
DEFAULT_TOP_K = 4

# --- ChromaDB ---
CHROMA_PERSIST_DIR = "./chroma_data"
COLLECTION_NAME = "knowledge_base"

# --- System prompt for RAG ---
RAG_SYSTEM_PROMPT = (
    "You are a helpful assistant that answers questions based on the provided documents. "
    "Use ONLY the information from the provided context to answer. "
    "If the context does not contain enough information to answer, say so clearly. "
    "Do not make up information."
)

CHAT_SYSTEM_PROMPT = (
    "You are a helpful AI assistant. Answer questions clearly and concisely."
)

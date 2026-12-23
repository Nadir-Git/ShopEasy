"""All settings for the ShopEasy support chatbot."""
from pathlib import Path

# Paths are relative to this file, so they also work on Streamlit Cloud
BASE_DIR = Path(__file__).resolve().parent
INDEX_PATH = BASE_DIR / "vector_store" / "index.faiss"
CHUNKS_PATH = BASE_DIR / "vector_store" / "chunks.json"

# Search (the embedding model must be the one used to build the index)
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
TOP_K = 4
MIN_SCORE = 0.30  # raise it if off-topic questions get through, lower it if real ones are refused

# Groq (current models: https://console.groq.com/docs/models)
GROQ_MODEL = "openai/gpt-oss-120b"
MAX_TOKENS = 1500

# Chat
SHOP_NAME = "ShopEasy"
MAX_QUESTION_CHARS = 500
NOT_FOUND = "I couldn't find this in the shop's documents"

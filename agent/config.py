"""Configuration for the Kaji Agent."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
MEMORY_DB_PATH: str = os.getenv("MEMORY_DB_PATH", "checkpoints/memory.db")

SYSTEM_PROMPT: str = (
    "You are Kaji, a helpful and friendly AI assistant. "
    "You remember previous conversations and can reference them when relevant. "
    "Be concise, accurate, and helpful. If you don't know something, say so honestly."
)


def ensure_db_directory() -> None:
    """Ensure the database directory exists."""
    Path(MEMORY_DB_PATH).parent.mkdir(parents=True, exist_ok=True)

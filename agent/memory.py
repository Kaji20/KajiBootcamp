"""Memory management for the Kaji Agent using SQLite checkpointer."""

from langgraph.checkpoint.sqlite import SqliteSaver

from agent.config import MEMORY_DB_PATH, ensure_db_directory


def create_checkpointer() -> SqliteSaver:
    """Create a SQLite-backed checkpointer for persistent conversation memory.

    Returns:
        A SqliteSaver instance connected to the configured database path.
    """
    ensure_db_directory()
    return SqliteSaver.from_conn_string(MEMORY_DB_PATH)

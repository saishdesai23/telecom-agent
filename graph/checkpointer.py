"""Persistence checkpointer wired to PostgreSQL for conversation memory."""
from langgraph.checkpoint.postgres import PostgresSaver
from core.config import settings


def get_checkpointer() -> PostgresSaver:
    return PostgresSaver.from_conn_string(settings.database_url)

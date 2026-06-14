# ─────────────────────────────────────────────────────────────────────────────
# embedding_cache.py
#
# Responsibilities:
#   • Cache embeddings
#   • Avoid recomputing embeddings
#   • Improve indexing performance
# ─────────────────────────────────────────────────────────────────────────────

from sqlalchemy import (
    Column,
    Integer,
    String,
    JSON,
)

from database.base import Base


class EmbeddingCache(Base):
    """
    Embedding cache table.
    """

    __tablename__ = "embedding_cache"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    content_hash = Column(
        String,
        unique=True,
        index=True,
        nullable=False,
    )

    embedding = Column(
        JSON,
        nullable=False,
    )
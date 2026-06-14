# ─────────────────────────────────────────────────────────────────────────────
# vector_mapping.py
#
# Responsibilities:
#   • Store vector/chunk mapping
#   • Enable citation reconstruction
#   • Enable traceability
# ─────────────────────────────────────────────────────────────────────────────

from sqlalchemy import (
    Column,
    Integer,
)

from database.base import Base


class VectorMapping(Base):
    """
    Maps FAISS vector IDs to chunks.
    """

    __tablename__ = "vector_mappings"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    vector_id = Column(
        Integer,
        unique=True,
        nullable=False,
        index=True,
    )

    chunk_id = Column(
        Integer,
        nullable=False,
        index=True,
    )

    document_id = Column(
        Integer,
        nullable=False,
        index=True,
    )
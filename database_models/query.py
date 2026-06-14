# ─────────────────────────────────────────────────────────────────────────────
# query.py
#
# Responsibilities:
#   • Store user queries
#   • Track latency
#   • Track retrieval metrics
#   • Track generation metrics
#   • Support monitoring dashboard
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Imports ──────────────────────────────────────────────────────────────

from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    Float,
    Text,
    DateTime,
)

from database.base import Base


# ── 2. Query Model ──────────────────────────────────────────────────────────

class Query(Base):
    """
    Stores query execution metrics.
    """

    __tablename__ = "queries"

    id = Column(Integer, primary_key=True, index=True)

    question = Column(Text, nullable=False)

    response = Column(Text, nullable=False)

    confidence = Column(Float)

    latency_ms = Column(Float)

    retrieval_time_ms = Column(Float)

    generation_time_ms = Column(Float)

    tokens_input = Column(Integer)

    tokens_output = Column(Integer)

    estimated_cost = Column(Float)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )
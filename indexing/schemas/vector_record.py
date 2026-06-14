# ─────────────────────────────────────────────────────────────────────────────
# vector_record.py
#
# Responsibilities:
#   • Standardized vector representation
# ─────────────────────────────────────────────────────────────────────────────

from dataclasses import dataclass


@dataclass
class VectorRecord:
    vector_id: int
    chunk_id: int
    document_id: int
    embedding: list[float]
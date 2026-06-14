# ─────────────────────────────────────────────────────────────────────────────
# retrieval_result.py
#
# Responsibilities:
#   • Standard retrieval output format
#   • Support citations + scoring + metadata
# ─────────────────────────────────────────────────────────────────────────────

from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class RetrievalResult(BaseModel):
    """
    Single retrieved chunk.
    """

    chunk_id: str
    document_id: int
    content: str

    score: float
    source: str

    metadata: Optional[Dict[str, Any]] = None


class RetrievalResponse(BaseModel):
    """
    Full retrieval response.
    """

    query: str
    results: List[RetrievalResult]
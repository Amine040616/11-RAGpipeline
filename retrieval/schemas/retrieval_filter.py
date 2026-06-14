# ─────────────────────────────────────────────────────────────────────────────
# retrieval_filter.py
#
# Responsibilities:
#   • Define filtering options for retrieval
#   • Control metadata constraints
#   • Support query-time filtering
# ─────────────────────────────────────────────────────────────────────────────

from pydantic import BaseModel
from typing import Optional, List


class RetrievalFilter(BaseModel):
    """
    Filters applied during retrieval.
    """

    source_types: Optional[List[str]] = None  # pdf, docx, url, txt, md
    document_ids: Optional[List[int]] = None
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    min_score: Optional[float] = None
# ─────────────────────────────────────────────────────────────────────────────
# reranker_provider.py
#
# Responsibilities:
#   • Define reranking interface
# ─────────────────────────────────────────────────────────────────────────────

from abc import ABC, abstractmethod
from typing import List, Tuple


class RerankerProvider(ABC):
    """
    Abstract reranker interface.
    """

    @abstractmethod
    def rerank(
        self,
        query: str,
        documents: List[str]
    ) -> List[Tuple[int, float]]:
        """
        Returns list of (index, score)
        """
        pass
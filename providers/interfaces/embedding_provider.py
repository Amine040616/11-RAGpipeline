# ─────────────────────────────────────────────────────────────────────────────
# embedding_provider.py
#
# Responsibilities:
#   • Standard interface for embedding models
#   • Expose embedding generation
#   • Expose embedding dimension
#   • Expose normalization capability
#   • Expose provider metadata
# ─────────────────────────────────────────────────────────────────────────────

from abc import ABC, abstractmethod
from typing import List


class EmbeddingProvider(ABC):
    """
    Abstract embedding provider.
    """

    @abstractmethod
    def embed(
        self,
        texts: List[str],
    ) -> List[List[float]]:
        """
        Generate embeddings.
        """
        pass

    @property
    @abstractmethod
    def embedding_dimension(self) -> int:
        """
        Return embedding vector dimension.
        """
        pass

    @property
    @abstractmethod
    def returns_normalized_embeddings(self) -> bool:
        """
        Indicates whether the provider already
        returns normalized embeddings.
        """
        pass

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """
        Human-readable provider name.
        Useful for monitoring, evaluation,
        debugging and dashboards.
        """
        pass
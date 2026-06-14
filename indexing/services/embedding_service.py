# ─────────────────────────────────────────────────────────────────────────────
# embedding_service.py
#
# Responsibilities:
#   • Central embedding service
#   • Hide provider implementation details
#   • Expose embedding generation
#   • Expose embedding dimension
#   • Guarantee embedding normalization
# ─────────────────────────────────────────────────────────────────────────────

import numpy as np

from providers.factories.provider_factory import (
    ProviderFactory,
)


class EmbeddingService:

    def __init__(self):
        self.provider = (
            ProviderFactory
            .get_embedding_provider()
        )

    def embed(
        self,
        texts: list[str],
    ):
        embeddings = self.provider.embed(
            texts
        )

        if self.provider.returns_normalized_embeddings:
            return embeddings

        normalized_embeddings = []

        for embedding in embeddings:

            vector = np.array(
                embedding,
                dtype=np.float32,
            )

            norm = np.linalg.norm(
                vector
            )

            if norm > 0:
                vector = vector / norm

            normalized_embeddings.append(
                vector.tolist()
            )

        return normalized_embeddings

    @property
    def embedding_dimension(self) -> int:
        """
        Return provider embedding dimension.
        """

        return self.provider.embedding_dimension

    @property
    def provider_name(self) -> str:
        """
        Return provider name.
        """

        return self.provider.provider_name
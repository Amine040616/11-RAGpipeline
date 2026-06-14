# ─────────────────────────────────────────────────────────────────────────────
# bge_provider.py
#
# Responsibilities:
#   • HuggingFace BGE embedding model wrapper
#   • Expose embedding dimension
#   • Expose provider metadata
# ─────────────────────────────────────────────────────────────────────────────

from sentence_transformers import SentenceTransformer

from config.manager import config_manager
from providers.interfaces.embedding_provider import (
    EmbeddingProvider,
)


class BGEEmbeddingProvider(EmbeddingProvider):
    """
    BGE embedding provider.
    """

    def __init__(self):
        settings = config_manager.settings

        self.model = SentenceTransformer(
            settings.embedding_model
        )

    def embed(
        self,
        texts,
    ):
        return self.model.encode(
            texts,
            normalize_embeddings=True,
        ).tolist()

    @property
    def embedding_dimension(self) -> int:
        """
        Automatically detect model output dimension.
        """

        return self.model.get_sentence_embedding_dimension()

    @property
    def returns_normalized_embeddings(self) -> bool:
        """
        BGE provider returns normalized vectors.
        """

        return True

    @property
    def provider_name(self) -> str:
        """
        Provider display name.
        """

        return "BGE"
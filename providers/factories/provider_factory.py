# ─────────────────────────────────────────────────────────────────────────────
# provider_factory.py
#
# Responsibilities:
#   • Central factory for all providers
#   • Decides implementation based on config
#   • Decouples system from concrete providers
# ─────────────────────────────────────────────────────────────────────────────

from config.manager import config_manager
from config.constants import (
    LLMProviderType,
    EmbeddingProviderType,
    RerankerProviderType,
)

from providers.llms.groq_provider import GroqProvider
from providers.embeddings.bge_provider import BGEEmbeddingProvider
from providers.rerankers.cross_encoder_provider import CrossEncoderReranker


class ProviderFactory:
    """
    Factory for dynamically creating providers.
    """

    # ── LLM Provider ────────────────────────────────────────────────────────

    @staticmethod
    def get_llm_provider():
        settings = config_manager.settings

        if settings.llm_provider == LLMProviderType.GROQ:
            return GroqProvider()

        raise ValueError(f"Unsupported LLM provider: {settings.llm_provider}")

    # ── Embedding Provider ───────────────────────────────────────────────────

    @staticmethod
    def get_embedding_provider():
        settings = config_manager.settings

        if settings.embedding_provider == EmbeddingProviderType.BGE:
            return BGEEmbeddingProvider()

        raise ValueError(
            f"Unsupported embedding provider: {settings.embedding_provider}"
        )

    # ── Reranker Provider ────────────────────────────────────────────────────

    @staticmethod
    def get_reranker_provider():
        settings = config_manager.settings

        if settings.reranker_provider == RerankerProviderType.CROSS_ENCODER:
            return CrossEncoderReranker()

        raise ValueError(
            f"Unsupported reranker provider: {settings.reranker_provider}"
        )
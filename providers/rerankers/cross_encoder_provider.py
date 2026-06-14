# ─────────────────────────────────────────────────────────────────────────────
# cross_encoder_provider.py
#
# Responsibilities:
#   • Cross-encoder reranking using HuggingFace model
# ─────────────────────────────────────────────────────────────────────────────

from sentence_transformers import CrossEncoder

from config.manager import config_manager
from providers.interfaces.reranker_provider import RerankerProvider


class CrossEncoderReranker(RerankerProvider):
    """
    Cross encoder reranker.
    """

    def __init__(self):
        settings = config_manager.settings

        self.model = CrossEncoder(settings.reranker_model)

    def rerank(self, query, documents):
        pairs = [(query, doc) for doc in documents]
        scores = self.model.predict(pairs)

        ranked = list(enumerate(scores))
        ranked.sort(key=lambda x: x[1], reverse=True)

        return ranked
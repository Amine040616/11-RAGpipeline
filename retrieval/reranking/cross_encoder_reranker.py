# ─────────────────────────────────────────────────────────────────────────────
# cross_encoder_reranker.py
#
# Responsibilities:
#   • Improve ranking using cross-encoder model
# ─────────────────────────────────────────────────────────────────────────────

from sentence_transformers import CrossEncoder


class CrossEncoderReranker:

    def __init__(self):
        self.model = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

    def rerank(self, query: str, chunks: list[dict]):
        if not chunks:
            return []

        pairs = [
            (query, c["content"])
            for c in chunks
        ]

        scores = self.model.predict(pairs)

        for i, score in enumerate(scores):
            chunks[i]["score"] = float(score)

        return sorted(
            chunks,
            key=lambda x: x["score"],
            reverse=True
        )

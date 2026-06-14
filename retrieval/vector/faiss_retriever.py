# ─────────────────────────────────────────────────────────────────────────────
# faiss_retriever.py
#
# Responsibilities:
#   • Perform FAISS similarity search
#   • Return ranked vector results
# ─────────────────────────────────────────────────────────────────────────────

import numpy as np

from indexing.stores.faiss_store import FaissStore
from indexing.services.embedding_service import EmbeddingService


class FaissRetriever:

    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.store = FaissStore(
            self.embedding_service.embedding_dimension
        )

    def retrieve(self, query: str, k: int = 5):
        query_embedding = self.embedding_service.embed([query])[0]

        scores, ids = self.store.search(
            query_embedding,
            k
        )

        return [
            {
                "chunk_id": str(i),
                "score": float(s)
            }
            for i, s in zip(ids, scores)
            if i != -1
        ]
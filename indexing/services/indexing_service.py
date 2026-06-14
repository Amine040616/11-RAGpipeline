# ─────────────────────────────────────────────────────────────────────────────
# indexing_service.py
#
# Responsibilities:
#   • Orchestrate indexing workflow
#   • Generate embeddings
#   • Store vectors in FAISS
#   • Persist index
# ─────────────────────────────────────────────────────────────────────────────

from indexing.services.embedding_service import (
    EmbeddingService,
)

from indexing.stores.faiss_store import (
    FaissStore,
)


class IndexingService:

    def __init__(self):

        self.embedding_service = (
            EmbeddingService()
        )

        self.faiss_store = (
            FaissStore(
                self.embedding_service.embedding_dimension
            )
        )

    def index_chunks(
        self,
        chunks: list[str],
        vector_ids: list[int],
    ):
        """
        Index chunks into FAISS.
        """

        embeddings = (
            self.embedding_service.embed(
                chunks
            )
        )

        for vector_id, embedding in zip(
            vector_ids,
            embeddings,
        ):
            self.faiss_store.add(
                vector_id,
                embedding,
            )

        self.faiss_store.save()

        return len(chunks)
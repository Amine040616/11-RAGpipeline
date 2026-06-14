# ─────────────────────────────────────────────────────────────────────────────
# faiss_store.py
#
# Responsibilities:
#   • Manage FAISS index
#   • Persist vectors
#   • Perform similarity search
#   • Automatically load existing index
#   • Expose index statistics
# ─────────────────────────────────────────────────────────────────────────────

import faiss
import numpy as np

from core.paths import path_manager


class FaissStore:

    INDEX_FILE = (
        path_manager.FAISS_INDEX_DIR
        / "rag.index"
    )

    def __init__(
        self,
        embedding_dimension: int,
    ):
        self.embedding_dimension = (
            embedding_dimension
        )

        if self.exists():
            self.load()
        else:
            self.index = faiss.IndexIDMap(
                faiss.IndexFlatIP(
                    embedding_dimension
                )
            )

    def add(
        self,
        vector_id: int,
        embedding: list[float],
    ):
        vector = np.array(
            [embedding],
            dtype=np.float32,
        )

        ids = np.array(
            [vector_id],
            dtype=np.int64,
        )

        self.index.add_with_ids(
            vector,
            ids,
        )

    def search(
        self,
        embedding: list[float],
        k: int,
    ):
        query = np.array(
            [embedding],
            dtype=np.float32,
        )

        scores, ids = self.index.search(
            query,
            k,
        )

        return scores[0], ids[0]

    def save(self):
        faiss.write_index(
            self.index,
            str(self.INDEX_FILE),
        )

    def load(self):
        self.index = faiss.read_index(
            str(self.INDEX_FILE)
        )

    def exists(self) -> bool:
        """
        Check whether the FAISS index
        already exists on disk.
        """

        return self.INDEX_FILE.exists()

    def total_vectors(self) -> int:
        """
        Return total vectors stored
        in the index.
        """

        return self.index.ntotal
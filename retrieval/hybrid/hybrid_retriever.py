from retrieval.vector.faiss_retriever import FaissRetriever
from retrieval.keyword.bm25_retriever import BM25Retriever
from retrieval.fusion.rrf_fusion import RRFFusion
from retrieval.reranking.cross_encoder_reranker import CrossEncoderReranker
from repositories.chunk_repository import ChunkRepository

from core.monitoring.tracker import Tracker


class HybridRetriever:

    def __init__(self, db_session):

        self.repo = ChunkRepository(db_session)

        chunks = [
            chunk for chunk in self.repo.get_all()
            if chunk.embedding_id
        ]

        self.documents = [chunk.content for chunk in chunks]
        self.doc_ids = [int(chunk.embedding_id) for chunk in chunks]

        self.faiss = FaissRetriever()

        # BM25 SAFE INIT (avoid empty crash)
        self.bm25 = BM25Retriever(self.documents, self.doc_ids) if self.documents else None

        self.fusion = RRFFusion()
        self.reranker = CrossEncoderReranker()

    def retrieve(self, query: str, k: int = 5, debug: bool = False):

        Tracker.start("retrieval_total")

        # ── FAISS ─────────────────────────────────────────────
        Tracker.start("faiss_retrieval")
        vector_results = self.faiss.retrieve(query, k)
        Tracker.stop("faiss_retrieval")

        print(f"[DEBUG][FAISS] {vector_results}")

        # ── BM25 ──────────────────────────────────────────────
        Tracker.start("bm25_retrieval")

        if self.bm25:
            keyword_results = self.bm25.retrieve(query, k)
        else:
            keyword_results = []

        Tracker.stop("bm25_retrieval")

        print(f"[DEBUG][BM25] {keyword_results}")

        # ── Fusion ────────────────────────────────────────────
        Tracker.start("fusion_rrf")

        fused = self.fusion.fuse([
            vector_results,
            keyword_results
        ])

        Tracker.stop("fusion_rrf")

        print(f"[DEBUG][FUSED] {fused}")

        # ── Hydration ─────────────────────────────────────────
        hydrated = []

        for item in fused:

            chunk = self.repo.get_by_embedding_id(item["chunk_id"])

            if not chunk:
                continue

            hydrated.append({
                "chunk_id": str(chunk.embedding_id),
                "document_id": chunk.document_id,
                "source": chunk.source,
                "content": chunk.content,
                "metadata": chunk.metadata_json,
                "score": item["score"],
            })

        # ── Reranking ─────────────────────────────────────────
        Tracker.start("reranking")

        reranked = self.reranker.rerank(query, hydrated)

        Tracker.stop("reranking")
        Tracker.stop("retrieval_total")

        print(f"[DEBUG][RERANKED] {reranked}")

        result = reranked[:k]

        if not debug:
            return result

        return {
            "results": result,
            "debug": {
                "faiss": vector_results,
                "bm25": keyword_results,
                "fused": fused,
                "reranked": result,
                "metrics": Tracker.get_report()
            }
        }
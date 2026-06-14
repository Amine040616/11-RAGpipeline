from rank_bm25 import BM25Okapi
import numpy as np


class BM25Retriever:

    def __init__(self, documents, doc_ids):

        self.doc_ids = doc_ids
        self.documents = documents

        self.tokenized_corpus = [
            doc.lower().split() for doc in documents
        ]

        self.bm25 = BM25Okapi(self.tokenized_corpus)

    def retrieve(self, query: str, k: int = 5):

        tokenized_query = query.lower().split()

        raw_scores = self.bm25.get_scores(tokenized_query)

        # ── NORMALIZE TO 0-1 RANGE ─────────────────────────────
        min_score = float(np.min(raw_scores))
        max_score = float(np.max(raw_scores))

        if max_score - min_score == 0:
            norm_scores = [0 for _ in raw_scores]
        else:
            norm_scores = [
                (s - min_score) / (max_score - min_score)
                for s in raw_scores
            ]

        results = list(zip(self.doc_ids, norm_scores))

        # sort by score desc
        results.sort(key=lambda x: x[1], reverse=True)

        return [
            {
                "chunk_id": str(doc_id),
                "score": float(score)
            }
            for doc_id, score in results[:k]
        ]
# ─────────────────────────────────────────────────────────────────────────────
# retrieval_metrics.py
#
# Responsibilities:
#   • Compute retrieval quality metrics
# ─────────────────────────────────────────────────────────────────────────────


class RetrievalMetrics:

    def recall_at_k(self, retrieved, relevant):
        retrieved_ids = [r["chunk_id"] for r in retrieved]
        return len(set(retrieved_ids) & set(relevant)) / len(relevant)

    def precision_at_k(self, retrieved, relevant):
        retrieved_ids = [r["chunk_id"] for r in retrieved]
        return len(set(retrieved_ids) & set(relevant)) / len(retrieved_ids)

    def mrr(self, retrieved, relevant):
        retrieved_ids = [r["chunk_id"] for r in retrieved]

        for i, doc_id in enumerate(retrieved_ids):
            if doc_id in relevant:
                return 1 / (i + 1)

        return 0.0

    def hit_rate(self, retrieved, relevant):
        retrieved_ids = [r["chunk_id"] for r in retrieved]
        return int(len(set(retrieved_ids) & set(relevant)) > 0)
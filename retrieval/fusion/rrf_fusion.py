# ─────────────────────────────────────────────────────────────────────────────
# rrf_fusion.py
#
# Responsibilities:
#   • Fuse multiple ranked lists
#   • Reciprocal Rank Fusion implementation
# ─────────────────────────────────────────────────────────────────────────────


class RRFFusion:

    def __init__(self, k: int = 60):
        self.k = k

    def fuse(self, lists: list[list[dict]]):

        scores = {}

        for result_list in lists:
            for rank, item in enumerate(result_list):

                chunk_id = item["chunk_id"]

                scores[chunk_id] = scores.get(chunk_id, 0) + 1 / (self.k + rank)

        fused = [
            {"chunk_id": k, "score": v}
            for k, v in scores.items()
        ]

        return sorted(
            fused,
            key=lambda x: x["score"],
            reverse=True
        )
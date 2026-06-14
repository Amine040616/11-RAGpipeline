# ─────────────────────────────────────────────────────────────────────────────
# mmr.py
#
# Responsibilities:
#   • Maximal Marginal Relevance re-ranking
#   • Reduce redundancy
# ─────────────────────────────────────────────────────────────────────────────

import numpy as np


class MMR:

    def __init__(self, lambda_param: float = 0.5):
        self.lambda_param = lambda_param

    def diversify(self, embeddings, scores, k=5):

        selected = []
        selected_idx = []

        for _ in range(min(k, len(embeddings))):

            best_score = -1
            best_idx = -1

            for i, emb in enumerate(embeddings):

                if i in selected_idx:
                    continue

                relevance = scores[i]

                diversity = 0
                if selected:
                    diversity = max(
                        np.dot(emb, embeddings[j])
                        for j in selected_idx
                    )

                mmr_score = (
                    self.lambda_param * relevance
                    - (1 - self.lambda_param) * diversity
                )

                if mmr_score > best_score:
                    best_score = mmr_score
                    best_idx = i

            selected_idx.append(best_idx)
            selected.append(embeddings[best_idx])

        return selected_idx
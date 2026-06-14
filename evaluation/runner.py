# ─────────────────────────────────────────────────────────────────────────────
# runner.py
#
# Responsibilities:
#   • Run evaluation pipeline
#   • Aggregate metrics
# ─────────────────────────────────────────────────────────────────────────────


import json

from evaluation.metrics.retrieval_metrics import RetrievalMetrics
from evaluation.metrics.generation_metrics import GenerationMetrics
from evaluation.metrics.system_metrics import SystemMetrics

from retrieval.hybrid.hybrid_retriever import HybridRetriever
from generation.generator.rag_generator import RAGGenerator
from database.session import SessionLocal


class EvaluationRunner:

    def __init__(self):

        self.retrieval_metrics = RetrievalMetrics()
        self.generation_metrics = GenerationMetrics()
        self.system_metrics = SystemMetrics()

    def run(self, dataset_path: str):

        with open(dataset_path, "r") as f:
            dataset = json.load(f)

        db = SessionLocal()

        retriever = HybridRetriever([], [])
        generator = RAGGenerator(db)

        results = []

        for item in dataset:

            query = item["query"]

            self.system_metrics.start()

            retrieved = retriever.retrieve(query)

            result = generator.generate(query, retrieved)

            latency = self.system_metrics.end()

            metrics = {
                "query": query,

                "retrieval": {
                    "hit_rate": self.retrieval_metrics.hit_rate(
                        retrieved,
                        item["expected_chunks"]
                    ),
                    "recall": self.retrieval_metrics.recall_at_k(
                        retrieved,
                        item["expected_chunks"]
                    ),
                    "mrr": self.retrieval_metrics.mrr(
                        retrieved,
                        item["expected_chunks"]
                    ),
                },

                "generation": {
                    "faithfulness": self.generation_metrics.faithfulness(
                        result["answer"],
                        [r["content"] for r in retrieved]
                    ),
                    "citation_coverage": self.generation_metrics.citation_coverage(
                        result["citations"],
                        item["expected_chunks"]
                    )
                },

                "system": {
                    "latency": latency
                }
            }

            results.append(metrics)

        return results
# ─────────────────────────────────────────────────────────────────────────────
# tracker.py
#
# Responsibilities:
#   • Provide easy-to-use monitoring decorators/helpers
#   • Wrap RAG pipeline stages
# ─────────────────────────────────────────────────────────────────────────────

from core.monitoring.metrics import metrics


class Tracker:
    """
    Simple tracking wrapper for pipeline stages.
    """

    @staticmethod
    def start(stage: str):
        metrics.start(stage)

    @staticmethod
    def stop(stage: str):
        metrics.stop(stage)

    @staticmethod
    def get_report():
        return metrics.report()
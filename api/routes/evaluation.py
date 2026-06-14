# ─────────────────────────────────────────────────────────────────────────────
# evaluation.py
#
# Responsibilities:
#   • Trigger evaluation pipeline
#   • Run retrieval metrics
# ─────────────────────────────────────────────────────────────────────────────

from fastapi import APIRouter

router = APIRouter()


@router.post("/")
def run_evaluation(payload: dict):

    return {
        "status": "evaluation_started",
        "dataset_size": len(payload.get("queries", []))
    }
# ─────────────────────────────────────────────────────────────────────────────
# startup_checks.py
#
# Responsibilities:
#   • Validate environment before app startup
#   • Fail fast on misconfiguration
#   • Ensure required directories exist
#   • Validate provider configuration
# ─────────────────────────────────────────────────────────────────────────────

from config.manager import config_manager
from config.constants import LLMProviderType
from core.paths import path_manager
from loguru import logger


def run_startup_checks():
    """
    Execute all startup validations.
    """

    settings = config_manager.settings

    logger.info("Running startup checks...")

    # ── 1. Ensure directories exist ──────────────────────────────────────────
    path_manager.ensure_directories()

    # ── 2. Validate LLM provider configuration ──────────────────────────────
    if settings.llm_provider == LLMProviderType.GROQ:
        if not settings.groq_api_key:
            raise RuntimeError("GROQ_API_KEY missing for GROQ provider")

    # ── 3. Validate retrieval weights (safety fallback) ─────────────────────
    total = round(settings.vector_weight + settings.bm25_weight, 4)
    if total != 1.0:
        raise RuntimeError("VECTOR_WEIGHT + BM25_WEIGHT must equal 1.0")

    # ── 4. Validate directories ──────────────────────────────────────────────
    if not path_manager.FAISS_INDEX_DIR.exists():
        raise RuntimeError("FAISS index directory missing")

    logger.info("Startup checks completed successfully")
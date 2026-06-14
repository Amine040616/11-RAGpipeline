# ─────────────────────────────────────────────────────────────────────────────
# constants.py
#
# Responsibilities:
#   • Define application-wide constants
#   • Define provider enums
#   • Define environment enums
#   • Centralize reusable configuration values
#   • Improve type safety throughout the application
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Standard Library Imports ──────────────────────────────────────────────

from enum import Enum


# ── 2. Environment Types ─────────────────────────────────────────────────────

class EnvironmentType(str, Enum):
    """
    Supported application environments.
    """

    DEVELOPMENT = "development"
    TESTING = "testing"
    PRODUCTION = "production"


# ── 3. LLM Providers ─────────────────────────────────────────────────────────

class LLMProviderType(str, Enum):
    """
    Supported LLM providers.
    """

    GROQ = "groq"


# ── 4. Embedding Providers ───────────────────────────────────────────────────

class EmbeddingProviderType(str, Enum):
    """
    Supported embedding providers.
    """

    BGE = "bge"


# ── 5. Reranker Providers ────────────────────────────────────────────────────

class RerankerProviderType(str, Enum):
    """
    Supported reranker providers.
    """

    CROSS_ENCODER = "cross_encoder"


# ── 6. Supported File Extensions ─────────────────────────────────────────────

SUPPORTED_FILE_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt",
    ".md",
}


# ── 7. Application Constants ─────────────────────────────────────────────────

DEFAULT_TOP_K = 8

DEFAULT_RRF_K = 60

DEFAULT_VECTOR_WEIGHT = 0.6

DEFAULT_BM25_WEIGHT = 0.4

DEFAULT_ENCODING = "utf-8"


# ── 8. Monitoring Constants ──────────────────────────────────────────────────

MAX_RECENT_QUERIES = 100

MAX_DASHBOARD_RESULTS = 20


# ── 9. Confidence Thresholds ─────────────────────────────────────────────────

HIGH_CONFIDENCE_THRESHOLD = 0.80

MEDIUM_CONFIDENCE_THRESHOLD = 0.60

LOW_CONFIDENCE_THRESHOLD = 0.40
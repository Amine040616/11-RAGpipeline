# ─────────────────────────────────────────────────────────────────────────────
# exceptions.py
#
# Responsibilities:
#   • Define custom application exceptions
#   • Standardize error handling across API
# ─────────────────────────────────────────────────────────────────────────────


class RAGBaseException(Exception):
    """
    Base exception for all application errors.
    """
    pass


class IngestionError(RAGBaseException):
    pass


class RetrievalError(RAGBaseException):
    pass


class EmbeddingError(RAGBaseException):
    pass


class ProviderError(RAGBaseException):
    pass
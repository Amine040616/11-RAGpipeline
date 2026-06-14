# ─────────────────────────────────────────────────────────────────────────────
# security.py
#
# Responsibilities:
#   • Basic input sanitization utilities
#   • Prevent unsafe query injection patterns
#   • Lightweight security helpers
# ─────────────────────────────────────────────────────────────────────────────


import re


def sanitize_query(query: str) -> str:
    """
    Clean user query from unsafe patterns.
    """

    query = query.strip()

    # remove excessive whitespace
    query = re.sub(r"\s+", " ", query)

    # remove potential script tags
    query = re.sub(r"<.*?>", "", query)

    return query
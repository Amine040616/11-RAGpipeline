# ─────────────────────────────────────────────────────────────────────────────
# hash_generator.py
#
# Responsibilities:
#   • Generate SHA256 hash for deduplication
# ─────────────────────────────────────────────────────────────────────────────

import hashlib


def generate_hash(content: str) -> str:
    """
    Generate SHA256 hash of document content.
    """

    return hashlib.sha256(content.encode("utf-8")).hexdigest()
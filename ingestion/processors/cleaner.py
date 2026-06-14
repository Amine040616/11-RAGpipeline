# ─────────────────────────────────────────────────────────────────────────────
# cleaner.py
#
# Responsibilities:
#   • Clean raw extracted text
#   • Normalize whitespace
#   • Remove noise
# ─────────────────────────────────────────────────────────────────────────────

import re


def clean_text(text: str) -> str:
    """
    Normalize and clean raw text.
    """

    text = text.strip()

    text = re.sub(r"\s+", " ", text)

    text = re.sub(r"<.*?>", "", text)

    return text
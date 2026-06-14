# ─────────────────────────────────────────────────────────────────────────────
# chunking_strategy.py
#
# Responsibilities:
#   • Select chunk size based on document type
#   • Centralize chunking configuration
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Imports ──────────────────────────────────────────────────────────────

from config.manager import config_manager


# ── 2. Strategy Selector ────────────────────────────────────────────────────

def get_chunk_config(file_type: str):
    """
    Return chunk configuration for document type.
    """

    settings = config_manager.settings

    strategies = {
        "pdf": (
            settings.pdf_chunk_size,
            settings.pdf_chunk_overlap,
        ),
        "docx": (
            settings.docx_chunk_size,
            settings.docx_chunk_overlap,
        ),
        "txt": (
            settings.txt_chunk_size,
            settings.txt_chunk_overlap,
        ),
        "md": (
            settings.md_chunk_size,
            settings.md_chunk_overlap,
        ),
    }

    return strategies.get(
        file_type,
        (
            settings.txt_chunk_size,
            settings.txt_chunk_overlap,
        ),
    )
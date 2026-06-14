# ─────────────────────────────────────────────────────────────────────────────
# md_loader.py
#
# Responsibilities:
#   • Load markdown files as raw text
# ─────────────────────────────────────────────────────────────────────────────

from ingestion.loaders.base_loader import BaseLoader


class MDLoader(BaseLoader):

    def load(self, source: str) -> str:
        with open(source, "r", encoding="utf-8") as f:
            return f.read()


def load_md(file_path: str) -> str:
    return MDLoader().load(file_path)

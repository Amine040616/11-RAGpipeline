# ─────────────────────────────────────────────────────────────────────────────
# txt_loader.py
#
# Responsibilities:
#   • Load plain text files
# ─────────────────────────────────────────────────────────────────────────────

from ingestion.loaders.base_loader import BaseLoader


class TXTLoader(BaseLoader):

    def load(self, source: str) -> str:
        with open(source, "r", encoding="utf-8") as f:
            return f.read()


def load_txt(file_path: str) -> str:
    return TXTLoader().load(file_path)

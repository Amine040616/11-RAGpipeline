# ─────────────────────────────────────────────────────────────────────────────
# docx_loader.py
#
# Responsibilities:
#   • Extract text from DOCX files
# ─────────────────────────────────────────────────────────────────────────────

import docx
from ingestion.loaders.base_loader import BaseLoader


class DOCXLoader(BaseLoader):

    def load(self, source: str) -> str:

        doc = docx.Document(source)

        text = "\n".join(
            para.text for para in doc.paragraphs
        )

        return text
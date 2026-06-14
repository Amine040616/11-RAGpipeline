# ─────────────────────────────────────────────────────────────────────────────
# pdf_loader.py
#
# Responsibilities:
#   • Extract text from PDF files
# ─────────────────────────────────────────────────────────────────────────────

from pypdf import PdfReader
from ingestion.loaders.base_loader import BaseLoader


class PDFLoader(BaseLoader):

    def load(self, source: str) -> str:

        reader = PdfReader(source)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text
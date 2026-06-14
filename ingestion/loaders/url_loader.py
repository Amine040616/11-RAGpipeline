# ─────────────────────────────────────────────────────────────────────────────
# url_loader.py
#
# Responsibilities:
#   • Extract readable text from web pages
# ─────────────────────────────────────────────────────────────────────────────

import requests
from bs4 import BeautifulSoup

from ingestion.loaders.base_loader import BaseLoader


class URLLoader(BaseLoader):

    def load(self, source: str) -> str:

        response = requests.get(source, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style"]):
            tag.decompose()

        return soup.get_text(separator=" ")
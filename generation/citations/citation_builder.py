# ─────────────────────────────────────────────────────────────────────────────
# citation_builder.py
#
# Responsibilities:
#   • Extract structured citations
#   • Normalize chunk references
# ─────────────────────────────────────────────────────────────────────────────


import re


class CitationBuilder:

    def extract(self, text: str):

        return re.findall(
            r"\[chunk_id:\s*(.*?)\]",
            text
        )
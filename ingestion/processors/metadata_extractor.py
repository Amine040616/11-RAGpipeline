# ─────────────────────────────────────────────────────────────────────────────
# metadata_extractor.py
#
# Responsibilities:
#   • Extract structured metadata for chunks
# ─────────────────────────────────────────────────────────────────────────────

import hashlib
from datetime import datetime


class MetadataExtractor:

    def extract(self, text: str, source: str, source_type: str):

        file_hash = hashlib.md5(text.encode()).hexdigest()

        return {
            "source": source,
            "source_type": source_type,
            "file_hash": file_hash,
            "created_at": datetime.utcnow().isoformat()
        }
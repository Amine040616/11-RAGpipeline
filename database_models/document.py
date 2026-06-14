# ─────────────────────────────────────────────────────────────────────────────
# document.py
#
# Responsibilities:
#   • Store uploaded documents metadata
#   • Support versioning + deduplication
# ─────────────────────────────────────────────────────────────────────────────

from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from database.base import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String, index=True)
    file_hash = Column(String, unique=True, index=True)

    version = Column(Integer, default=1)

    source_type = Column(String)  # pdf, docx, url, txt, md

    created_at = Column(DateTime, default=datetime.utcnow)

    # relationship handled from Chunk side (no duplication needed)
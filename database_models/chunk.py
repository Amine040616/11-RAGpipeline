# database_models/chunk.py

from sqlalchemy import Column, Integer, String, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from database.base import Base


class Chunk(Base):
    __tablename__ = "chunks"

    id = Column(Integer, primary_key=True, index=True)

    document_id = Column(Integer, ForeignKey("documents.id"), index=True)

    content = Column(Text, nullable=False)

    chunk_index = Column(Integer, nullable=False)

    embedding_id = Column(String, index=True, unique=True)

    source = Column(String, nullable=False)

    metadata_json = Column(JSON, nullable=True)

    # ✅ NEW: deduplication hash
    chunk_hash = Column(String, index=True, unique=True)

    document = relationship("Document", backref="chunks")
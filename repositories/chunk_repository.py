# repositories/chunk_repository.py

from sqlalchemy.orm import Session
from database_models.chunk import Chunk


class ChunkRepository:

    def __init__(self, db: Session):
        self.db = db

    def bulk_create(self, chunks):
        self.db.add_all(chunks)
        self.db.commit()
        return chunks

    def get_by_document(self, document_id: int):
        return (
            self.db.query(Chunk)
            .filter_by(document_id=document_id)
            .all()
        )

    def get_all(self):
        return self.db.query(Chunk).all()

    # ─────────────────────────────────────────────
    # NEW: dedup support
    # ─────────────────────────────────────────────

    def get_by_hash(self, chunk_hash: str):
        return (
            self.db.query(Chunk)
            .filter_by(chunk_hash=chunk_hash)
            .first()
        )

    # ─────────────────────────────────────────────
    # retrieval support
    # ─────────────────────────────────────────────

    def get_by_embedding_id(self, embedding_id: str):
        return (
            self.db.query(Chunk)
            .filter_by(embedding_id=str(embedding_id))
            .first()
        )

    def get_by_embedding_ids(self, embedding_ids: list[str]):
        return (
            self.db.query(Chunk)
            .filter(
                Chunk.embedding_id.in_([str(i) for i in embedding_ids])
            )
            .all()
        )
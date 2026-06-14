from sqlalchemy.orm import Session

from database_models.embedding_cache import (
    EmbeddingCache,
)


class EmbeddingCacheRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_hash(
        self,
        content_hash: str,
    ):
        return (
            self.db.query(EmbeddingCache)
            .filter_by(
                content_hash=content_hash
            )
            .first()
        )

    def create(
        self,
        content_hash: str,
        embedding: list,
    ):
        record = EmbeddingCache(
            content_hash=content_hash,
            embedding=embedding,
        )

        self.db.add(record)
        self.db.commit()

        return record
import hashlib

from repositories.embedding_cache_repository import (
    EmbeddingCacheRepository,
)


class CacheService:

    def __init__(
        self,
        repository: EmbeddingCacheRepository,
    ):
        self.repository = repository

    def get(
        self,
        text: str,
    ):
        content_hash = hashlib.sha256(
            text.encode()
        ).hexdigest()

        return self.repository.get_by_hash(
            content_hash
        )

    def store(
        self,
        text: str,
        embedding: list,
    ):
        content_hash = hashlib.sha256(
            text.encode()
        ).hexdigest()

        return self.repository.create(
            content_hash,
            embedding,
        )
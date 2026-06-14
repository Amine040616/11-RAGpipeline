# ─────────────────────────────────────────────────────────────────────────────
# mapping_store.py
#
# Responsibilities:
#   • Wrapper around vector mapping repository
# ─────────────────────────────────────────────────────────────────────────────

from repositories.vector_mapping_repository import (
    VectorMappingRepository,
)


class MappingStore:

    def __init__(
        self,
        repository: VectorMappingRepository,
    ):
        self.repository = repository

    def add_mapping(
        self,
        vector_id,
        chunk_id,
        document_id,
    ):
        return self.repository.create(
            vector_id,
            chunk_id,
            document_id,
        )

    def get_mapping(
        self,
        vector_id,
    ):
        return self.repository.get_by_vector_id(
            vector_id
        )
from sqlalchemy.orm import Session

from database_models.vector_mapping import (
    VectorMapping,
)


class VectorMappingRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        vector_id: int,
        chunk_id: int,
        document_id: int,
    ):
        mapping = VectorMapping(
            vector_id=vector_id,
            chunk_id=chunk_id,
            document_id=document_id,
        )

        self.db.add(mapping)
        self.db.commit()

        return mapping

    def get_by_vector_id(
        self,
        vector_id: int,
    ):
        return (
            self.db.query(VectorMapping)
            .filter_by(
                vector_id=vector_id
            )
            .first()
        )
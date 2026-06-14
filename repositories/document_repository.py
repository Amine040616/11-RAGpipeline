# ─────────────────────────────────────────────────────────────────────────────
# document_repository.py
#
# Responsibilities:
#   • CRUD operations for documents
# ─────────────────────────────────────────────────────────────────────────────

from sqlalchemy.orm import Session

from database_models.document import Document


class DocumentRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, doc: Document):
        self.db.add(doc)
        self.db.commit()
        self.db.refresh(doc)
        return doc

    def get_by_hash(self, file_hash: str):
        return self.db.query(Document).filter_by(file_hash=file_hash).first()

    def list_all(self):
        return self.db.query(Document).all()
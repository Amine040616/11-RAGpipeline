from sqlalchemy.orm import Session
from database_models.query import Query


class QueryRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, query: Query):
        self.db.add(query)
        self.db.commit()
        self.db.refresh(query)
        return query

    def list_recent(self, limit=50):
        return (
            self.db.query(Query)
            .order_by(Query.created_at.desc())
            .limit(limit)
            .all()
        )
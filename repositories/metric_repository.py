from sqlalchemy.orm import Session
from database_models.metric import Metric


class MetricRepository:

    def __init__(self, db: Session):
        self.db = db

    def record(self, metric: Metric):
        self.db.add(metric)
        self.db.commit()
        self.db.refresh(metric)
        return metric

    def list_by_category(self, category: str):
        return self.db.query(Metric).filter_by(category=category).all()
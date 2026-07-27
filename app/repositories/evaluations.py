from sqlalchemy.orm import Session

from app.models.evaluation import Evaluation


class EvaluationRepository:
    def __init__(self, db: Session): self.db = db
    def create(self, item: Evaluation) -> Evaluation:
        self.db.add(item); self.db.commit(); self.db.refresh(item); return item

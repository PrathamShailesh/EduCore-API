import time
from datetime import datetime, timezone

from app.db.session import SessionLocal
from app.models.evaluation import Evaluation, EvaluationStatus


def process_evaluation(evaluation_id: int) -> None:
    db = SessionLocal()
    try:
        item = db.get(Evaluation, evaluation_id)
        if item is None: return
        item.status = EvaluationStatus.PROCESSING; db.commit()
        time.sleep(1)
        item.status = EvaluationStatus.COMPLETED
        item.result = {"summary": "Evaluation completed", "score": 85, "generated": True}
        item.completed_at = datetime.now(timezone.utc)
        db.commit()
    except Exception:
        db.rollback()
        if item: item.status = EvaluationStatus.FAILED; db.commit()
        raise
    finally: db.close()

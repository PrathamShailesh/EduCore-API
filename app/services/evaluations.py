from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.evaluation import Evaluation, EvaluationStatus
from app.models.user import Role, User
from app.queue.connection import get_evaluation_queue
from app.repositories.evaluations import EvaluationRepository
from app.services.sessions import SessionService


class EvaluationService:
    def __init__(self, db: Session): self.db = db
    def trigger(self, session_id: int, user: User) -> Evaluation:
        session = SessionService(self.db).get_authorized(session_id, user)
        if user.role == Role.PARENT: raise HTTPException(status_code=403, detail="Parents cannot trigger evaluations")
        evaluation = EvaluationRepository(self.db).create(Evaluation(session_id=session.id, status=EvaluationStatus.QUEUED))
        get_evaluation_queue().enqueue("app.workers.evaluation_worker.process_evaluation", evaluation.id)
        return evaluation

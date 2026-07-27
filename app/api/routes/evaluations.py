from fastapi import APIRouter, Depends

from app.auth.dependencies import DB, current_user
from app.models.user import User
from app.schemas.evaluation import EvaluationRead
from app.services.evaluations import EvaluationService

router = APIRouter(prefix="/evaluations", tags=["evaluations"])

@router.post("/{session_id}/trigger", response_model=EvaluationRead, status_code=202)
def trigger_evaluation(session_id: int, db: DB, user: User = Depends(current_user)):
    return EvaluationService(db).trigger(session_id, user)

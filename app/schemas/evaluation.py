from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.models.evaluation import EvaluationStatus


class EvaluationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int
    status: EvaluationStatus
    result: dict | None
    created_at: datetime
    completed_at: datetime | None

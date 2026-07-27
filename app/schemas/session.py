from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.session import SessionStatus


class SessionCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    scheduled_at: datetime
    status: SessionStatus = SessionStatus.SCHEDULED


class SessionUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    scheduled_at: datetime | None = None
    status: SessionStatus | None = None


class SessionRead(SessionCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    teacher_id: int
    created_at: datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.session import AcademicSession


class SessionRepository:
    def __init__(self, db: Session): self.db = db
    def get(self, session_id: int) -> AcademicSession | None: return self.db.get(AcademicSession, session_id)
    def list(self) -> list[AcademicSession]: return list(self.db.scalars(select(AcademicSession).order_by(AcademicSession.scheduled_at)))
    def create(self, item: AcademicSession) -> AcademicSession:
        self.db.add(item); self.db.commit(); self.db.refresh(item); return item
    def save(self, item: AcademicSession) -> AcademicSession:
        self.db.commit(); self.db.refresh(item); return item
    def delete(self, item: AcademicSession) -> None: self.db.delete(item); self.db.commit()

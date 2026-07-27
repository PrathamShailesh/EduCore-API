from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.cache.redis import SessionCache
from app.models.session import AcademicSession
from app.models.user import Role, User
from app.repositories.sessions import SessionRepository
from app.schemas.session import SessionCreate, SessionRead, SessionUpdate


class SessionService:
    def __init__(self, db: Session): self.repo = SessionRepository(db); self.cache = SessionCache()
    def list(self) -> list[SessionRead]:
        cached = self.cache.get()
        if cached: return [SessionRead.model_validate(item) for item in cached]
        values = [SessionRead.model_validate(item) for item in self.repo.list()]
        self.cache.set([item.model_dump(mode="json") for item in values])
        return values
    def get_authorized(self, session_id: int, user: User) -> AcademicSession:
        item = self.repo.get(session_id)
        if not item: raise HTTPException(status_code=404, detail="Session not found")
        # Parent-child enrollment is deliberately a future extension; parents receive no sessions until it exists.
        if user.role == Role.TEACHER and item.teacher_id != user.id:
            raise HTTPException(status_code=403, detail="You may only access your own sessions")
        if user.role == Role.PARENT:
            raise HTTPException(status_code=403, detail="Parent session access requires a child enrollment")
        return item
    def create(self, data: SessionCreate, teacher: User) -> AcademicSession:
        item = self.repo.create(AcademicSession(**data.model_dump(), teacher_id=teacher.id)); self.cache.invalidate(); return item
    def update(self, item: AcademicSession, data: SessionUpdate) -> AcademicSession:
        for key, value in data.model_dump(exclude_unset=True).items(): setattr(item, key, value)
        result = self.repo.save(item); self.cache.invalidate(); return result
    def delete(self, item: AcademicSession) -> None: self.repo.delete(item); self.cache.invalidate()

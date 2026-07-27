from fastapi import APIRouter, Depends, Response, status

from app.auth.dependencies import DB, current_user, require_roles
from app.models.user import Role, User
from app.schemas.session import SessionCreate, SessionRead, SessionUpdate
from app.services.sessions import SessionService

router = APIRouter(prefix="/sessions", tags=["sessions"])

@router.get("", response_model=list[SessionRead])
def list_sessions(db: DB, user: User = Depends(current_user)):
    service = SessionService(db)
    if user.role == Role.PARENT:
        return []  # Enrollment-based filtering is added with the student domain.
    items = service.list()
    return items if user.role == Role.ADMIN else [item for item in items if item.teacher_id == user.id]

@router.post("", response_model=SessionRead, status_code=201)
def create_session(data: SessionCreate, db: DB, user: User = Depends(require_roles(Role.ADMIN, Role.TEACHER))): return SessionService(db).create(data, user)

@router.get("/{session_id}", response_model=SessionRead)
def get_session(session_id: int, db: DB, user: User = Depends(current_user)): return SessionService(db).get_authorized(session_id, user)

@router.put("/{session_id}", response_model=SessionRead)
def update_session(session_id: int, data: SessionUpdate, db: DB, user: User = Depends(require_roles(Role.ADMIN, Role.TEACHER))):
    service = SessionService(db); return service.update(service.get_authorized(session_id, user), data)

@router.delete("/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_session(session_id: int, db: DB, user: User = Depends(require_roles(Role.ADMIN, Role.TEACHER))):
    service = SessionService(db); service.delete(service.get_authorized(session_id, user)); return Response(status_code=204)

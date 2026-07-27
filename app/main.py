from fastapi import FastAPI

from app.api.routes import auth, evaluations, sessions
from app.core.logging import configure_logging

configure_logging()
app = FastAPI(title="EduCore API", version="0.1.0", description="Academic session and evaluation management service.")
app.include_router(auth.router)
app.include_router(sessions.router)
app.include_router(evaluations.router)

@app.get("/health", tags=["operations"])
def health() -> dict[str, str]: return {"status": "ok"}

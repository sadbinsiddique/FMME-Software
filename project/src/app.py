from fastapi import FastAPI

from .auth.router import router as auth_router
from .users.models import User
from .users.router import router as users_router

app = FastAPI(title="FMME", version="1.0.0")

app.include_router(users_router)
app.include_router(auth_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}

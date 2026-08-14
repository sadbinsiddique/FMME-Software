from fastapi import FastAPI

from src.auth.router import router as auth_router
from src.database import Base, engine
from src.users.models import User
from src.users.router import router as users_router

<<<<<<< HEAD
app = FastAPI(title="FMME Software", version="1.0.0")
=======
app = FastAPI(title="FMME", version="1.0.0")
>>>>>>> 872c5ff (init)

Base.metadata.create_all(bind=engine)

app.include_router(users_router)
app.include_router(auth_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}

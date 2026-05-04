from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings
from app.core.database import engine, Base
from app.routers import auth, users, songs, setlist, categories

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Cancionero App API",
    description="Backend API para la aplicación de gestión de canciones y setlists.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.allowed_origins.split(",") if origin.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(songs.router, prefix="/api/songs", tags=["songs"])
app.include_router(setlist.router, prefix="/api/setlist", tags=["setlist"])
app.include_router(categories.router, prefix="/api/categories", tags=["categories"])


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/api/health")
def api_health_check():
    return {"status": "ok", "api": True}


@app.exception_handler(SQLAlchemyError)
def sqlalchemy_exception_handler(request, exc):
    return JSONResponse(status_code=500, content={"detail": "Database error"})

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.routes.admin import router as admin_router
from app.routes.content import router as content_router
from app.routes.health import router as health_router
from app.routes.projects import router as projects_router

settings = get_settings()
app = FastAPI(title="Santhosh Portfolio API", version="0.3.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix="/api")
app.include_router(admin_router, prefix="/api")
app.include_router(projects_router, prefix="/api")
app.include_router(content_router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Santhosh Portfolio API", "health": "/api/health", "docs": "/docs"}

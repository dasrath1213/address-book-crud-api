from fastapi import FastAPI
from app.core.config import settings
from app.core.logging_config import setup_logging
from app.db.database import Base, engine
from app.api.routes import router

setup_logging()

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="API for managing addresses and searching by geographic distance.",
)

Base.metadata.create_all(bind=engine)

app.include_router(router)
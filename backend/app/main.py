from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.logging_config import logger
from app.core.database import engine
from app.models.base import Base

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info(f"Starting up {settings.APP_NAME}...")
    logger.info("Connecting to Supabase Database and ensuring tables exist...")
    
    async with engine.begin() as conn:
        # For a production app you use Alembic migrations. 
        # For Phase 1 development, this guarantees your Supabase schema is instantly active.
        await conn.run_sync(Base.metadata.create_all)
        
    logger.info("Database tables verified.")
    yield
    # Shutdown
    logger.info("Shutting down Application...")
    await engine.dispose()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow local frontend development requests
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    logger.debug("Root path accessed")
    return {"message": f"Welcome to {settings.APP_NAME} API"}

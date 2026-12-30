from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

from app.core.config import settings
from app.database import get_db
from app.api.routes.task import router as task_router
from app.api.routes.auth import router as auth_router

app = FastAPI(title=settings.APP_NAME)


app.include_router(task_router)
app.include_router(auth_router)


@app.get("/")
async def home():
    return {
        "message": "Welcome to WorkTrack API",
        "environment": settings.APP_ENV
    }


@app.get("/db-check")
async def database_check(
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(text("SELECT 1"))

    return {
        "message": "Database connected successfully",
        "result": result.scalar()
    }
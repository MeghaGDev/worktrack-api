from fastapi import FastAPI, Depends ,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text,select

from app.core.config import settings
from app.database import get_db
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskResponse ,TaskUpdate

app = FastAPI(title=settings.APP_NAME)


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


@app.post("/tasks", response_model=TaskResponse, status_code=201)
async def create_task(
    task_data: TaskCreate,
    db: AsyncSession = Depends(get_db)
):
    # Create SQLAlchemy object
    new_task = Task(
        title=task_data.title,
        description=task_data.description
    )

    # Add object to database session
    db.add(new_task)

    # Save changes to database
    await db.commit()

    # Refresh object to get database-generated values
    await db.refresh(new_task)

    return new_task


# get all tasks

@app.get("/tasks", response_model=list[TaskResponse])
async def get_tasks(
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Task))

    tasks = result.scalars().all()

    return tasks


@app.get("/tasks/{task_id}", response_model=TaskResponse)
async def get_by_id(
    task_id: int,
    db:AsyncSession = Depends(get_db)
):

    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@app.patch("/tasks/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    task_data: TaskUpdate,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Task).where(Task.id == task_id)
    )

    task = result.scalar_one_or_none()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    update_data = task_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(task, key, value)

    await db.commit()
    await db.refresh(task)

    return task

@app.delete("/tasks/{task_id}")
async def delete_task(
    task_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Task).where(Task.id == task_id)
    )

    task = result.scalar_one_or_none()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    await db.delete(task)
    await db.commit()

    return {
        "message": "Task deleted successfully"
    }
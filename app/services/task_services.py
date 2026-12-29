from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.task import TaskCreate, TaskUpdate

from app.repositories.task_repository import (
    create_task as create_task_repo,
    get_all_tasks as get_all_tasks_repo,
    get_task_by_id as get_task_by_id_repo,
    update_task as update_task_repo,
    delete_task as delete_task_repo
)


async def create_task_service(
    task_data: TaskCreate,
    db: AsyncSession
):
    data = task_data.model_dump()
    return await create_task_repo(db, data)


async def get_all_tasks_service(db: AsyncSession):
    return await get_all_tasks_repo(db)


async def get_task_by_id_service(
    task_id: int,
    db: AsyncSession
):
    task = await get_task_by_id_repo(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


async def update_task_service(
    task_id: int,
    task_data: TaskUpdate,
    db: AsyncSession
):
    task = await get_task_by_id_service(task_id, db)

    update_data = task_data.model_dump(exclude_unset=True)

    return await update_task_repo(db, task, update_data)


async def delete_task_service(
    task_id: int,
    db: AsyncSession
):
    task = await get_task_by_id_service(task_id, db)

    return await delete_task_repo(db, task)
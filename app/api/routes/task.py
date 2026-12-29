from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate

from app.services.task_services import (
    create_task_service,
    get_all_tasks_service,
    get_task_by_id_service,
    update_task_service,
    delete_task_service
)


router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.post("", response_model=TaskResponse, status_code=201)
async def create_task_route(
    task_data: TaskCreate,
    db: AsyncSession = Depends(get_db)
):
    return await create_task_service(task_data, db)


@router.get("", response_model=list[TaskResponse])
async def get_tasks_route(
    db: AsyncSession = Depends(get_db)
):
    return await get_all_tasks_service(db)


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task_route(
    task_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await get_task_by_id_service(task_id, db)


@router.patch("/{task_id}", response_model=TaskResponse)
async def update_task_route(
    task_id: int,
    task_data: TaskUpdate,
    db: AsyncSession = Depends(get_db)
):
    return await update_task_service(task_id, task_data, db)


@router.delete("/{task_id}")
async def delete_task_route(
    task_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await delete_task_service(task_id, db)
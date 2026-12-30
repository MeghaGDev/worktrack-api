
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.task import (
    TaskCreate,
    TaskResponse,
    TaskUpdate
)

from app.core.dependencies import get_current_user
from app.models.user import User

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
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await create_task_service(
        task_data,
        db,
        current_user.id
    )


@router.get("", response_model=list[TaskResponse])
async def get_tasks_route(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await get_all_tasks_service(
        db,
        current_user.id
    )


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task_route(
    task_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await get_task_by_id_service(
        task_id,
        db,
        current_user.id
    )


@router.patch("/{task_id}", response_model=TaskResponse)
async def update_task_route(
    task_id: int,
    task_data: TaskUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await update_task_service(
        task_id,
        task_data,
        db,
        current_user.id
    )


@router.delete("/{task_id}")
async def delete_task_route(
    task_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await delete_task_service(
        task_id,
        db,
        current_user.id
    )

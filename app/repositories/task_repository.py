from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task


async def create_task(db: AsyncSession, task_data: dict):
    new_task = Task(**task_data)

    db.add(new_task)
    await db.commit()
    await db.refresh(new_task)

    return new_task


async def get_all_tasks(db: AsyncSession):
    result = await db.execute(select(Task))
    return result.scalars().all()


async def get_task_by_id(db: AsyncSession, task_id: int):
    result = await db.execute(
        select(Task).where(Task.id == task_id)
    )
    return result.scalar_one_or_none()


async def update_task(db: AsyncSession, task: Task, update_data: dict):
    for key, value in update_data.items():
        setattr(task, key, value)

    await db.commit()
    await db.refresh(task)

    return task


async def delete_task(db: AsyncSession, task: Task):
    await db.delete(task)
    await db.commit()

    return {"message": "Task deleted successfully"}
from app.schemas.task import TaskCreate

task = TaskCreate(
    title = "Learn FastAPI",
    description = "Build WorkTrack API"
)

print(task.model_dump())
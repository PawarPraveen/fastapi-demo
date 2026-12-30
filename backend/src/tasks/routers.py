from src.utils.db import get_db
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.tasks import controller
from src.tasks.dtos import TaskSchema

task_router = APIRouter(prefix="/tasks")

@task_router.post("/create")
def create_task(
    task: TaskSchema,
    db: Session = Depends(get_db),
):
    return controller.create_task(task, db)
from fastapi import APIRouter
from src.tasks.controller import create_task
from src.tasks import controller
from src.tasks.dtos import TaskSchema

task_router = APIRouter(prefix="/tasks")

@task_router.post("/create")
def create_task(task: TaskSchema):
    return controller.create_task(task)
from src.tasks.dtos import TaskSchema
def create_task(task: TaskSchema):
    # logic
    print(f"Task Title: {task.title}")
    return {"status": "Task created successfully", "task": task}
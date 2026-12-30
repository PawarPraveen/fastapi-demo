from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import task_model
def create_task(task: TaskSchema, db : Session):
    
    # logic
    data = task.model_dump()
    db_task = task_model(title = data["title"], 
                         description = data["description"],
                         is_completed = data["is_completed"]
                         )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    #print(f"Task Title: {db_task.title}")
    return {"status": "Task created successfully", "task": db_task}
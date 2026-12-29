from fastapi import FastAPI, Request
from src.utils.db import Base, engine
from src.tasks.models import task_model
from src.tasks.routers import task_router, create_task

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI with SQLAlchemy")


app.include_router(task_router)

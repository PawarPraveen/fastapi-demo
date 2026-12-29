from sqlalchemy import Boolean, Column, Integer, String
from src.utils.db import Base

class task_model(Base):
    __tablename__ = "user_tasks"
    
    id = Column(Integer, primary_key = True, index = True)
    title = Column(String)
    description = Column(String)
    is_completed = Column(Boolean, default = False)

    
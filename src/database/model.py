from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Text, UUID, Enum

from src.schemas.task import TaskStatus


Base = declarative_base()


class TaskModel(Base):
    __tablename__ = 'task'
    id = Column(UUID, primary_key=True, nullable=False)
    title = Column(Text, nullable=False)
    description = Column(Text, nullable=False)
    status = Column(Enum(TaskStatus), nullable=False)

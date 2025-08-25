from uuid import UUID
from typing import Optional
from enum import Enum

from pydantic import BaseModel, ConfigDict


class TaskStatus(Enum):
    created = "created"
    in_progress = "in_progress"
    completed = "completed"


class ResponseSchema(BaseModel):
    task_id: UUID


class TaskInputSchema(BaseModel):
    title: str
    description: str
    status: TaskStatus


class TaskSchema(TaskInputSchema):
    id: UUID

    model_config = ConfigDict(from_attributes=True)


class TaskUpdateSchema(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None

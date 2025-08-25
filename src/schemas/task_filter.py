from typing import Optional

from sqlalchemy import and_
from sqlalchemy.sql.selectable import Select
from fastapi_filter.base.filter import BaseFilterModel

from src.schemas.task import TaskStatus
from src.database.model import TaskModel


class TaskFilter(BaseFilterModel):
    status: Optional[TaskStatus] = None

    def filter(self, query: Select) -> Select:
        conditions = []

        if self.status is not None:
            conditions.append(getattr(TaskModel, "status") == self.status)

        query = query.filter(and_(*conditions))

        return query

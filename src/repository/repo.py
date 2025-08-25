from uuid import uuid4, UUID

from sqlalchemy import select, update, func, delete
from fastapi import HTTPException
from fastapi_pagination import Params, Page

from src.schemas.task import TaskInputSchema, TaskSchema, ResponseSchema, TaskUpdateSchema
from src.database.db_connect import async_session
from src.database.model import TaskModel
from src.schemas.task_filter import TaskFilter


class Repository:
    def __init__(self):
        self._session = async_session

    async def create_task(self, task_model: TaskInputSchema) -> ResponseSchema:
        new_id = uuid4()
        task_model = TaskModel(id=new_id, **task_model.model_dump())

        async with self._session as session:
            session.add(task_model)
            await session.commit()

        return ResponseSchema(task_id=new_id)

    async def update_task(self, task_id: UUID, task: TaskUpdateSchema) -> TaskSchema:
        query = select(TaskModel).where(TaskModel.id == task_id)

        async with self._session as session:
            result = await session.execute(query)
            old_task = result.scalar_one_or_none()
            if old_task is None:
                raise HTTPException(status_code=404, detail="Task Not Found")

            result = TaskSchema.model_validate(old_task).model_dump()
            result.update(task.model_dump(exclude_unset=True))

            query = update(TaskModel).values(**task.model_dump(exclude_unset=True)).where(TaskModel.id == task_id)
            await session.execute(query)
            await session.commit()

        return result

    async def get_task(self, task_id: UUID) -> TaskSchema:
        query = select(TaskModel).where(TaskModel.id == task_id)

        async with self._session as session:
            result = await session.execute(query)
            task = result.scalar_one_or_none()
            if task is None:
                raise HTTPException(status_code=404, detail="Task Not Found")

            return TaskSchema.model_validate(task)

    async def get_task_list(self, params: Params, filters: TaskFilter) -> Page[TaskSchema]:
        base_query = select(TaskModel)
        query = filters.filter(base_query)

        async with self._session as session:
            count_query = select(func.count()).select_from(query.subquery())
            count_result = await session.execute(count_query)
            total = count_result.scalar_one()
            pages = (total + params.size - 1) // params.size

            query = query.offset((params.page - 1) * params.size).limit(params.size)

            result = await session.execute(query)
            tasks = result.scalars().all()

            return Page(items=[TaskSchema.model_validate(i_elem) for i_elem in tasks],
                        total=total,
                        page=params.page,
                        size=params.size,
                        pages=pages)

    async def delete_task(self, task_id: UUID) -> None:
        query = delete(TaskModel).where(TaskModel.id == task_id)

        async with self._session as session:
            result = await session.execute(query)
            await session.commit()

            if result.rowcount == 0:
                raise HTTPException(status_code=404, detail="Task Not Found")


repo = Repository()


def get_repo() -> Repository:
    return repo

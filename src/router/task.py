from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from fastapi_pagination import Params, Page
from fastapi_filter import FilterDepends

from src.schemas.task import TaskInputSchema, ResponseSchema, TaskUpdateSchema, TaskSchema
from src.repository.repo import Repository, get_repo
from src.schemas.task_filter import TaskFilter


router = APIRouter(prefix="/task", tags=["Task"])


@router.post("", response_model=ResponseSchema, status_code=201)
async def create_task(
    task: TaskInputSchema,
    repo: Repository = Depends(get_repo),
) -> ResponseSchema:
    """Эндпоинт для создания новой задачи"""
    try:
        return await repo.create_task(task)
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.patch("/{task_id}", response_model=TaskSchema, status_code=200)
async def update_task(
    task_id: UUID,
    task: TaskUpdateSchema,
    repo: Repository = Depends(get_repo),
) -> TaskSchema:
    """Эндпоинт для обновления задачи"""
    try:
        return await repo.update_task(task_id, task)
    except HTTPException as e:
        raise e
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/{task_id}", response_model=TaskSchema, status_code=200)
async def get_task(
    task_id: UUID,
    repo: Repository = Depends(get_repo),
) -> TaskSchema:
    """Эндпоинт для получения задачи по id"""
    try:
        return await repo.get_task(task_id)
    except HTTPException as e:
        raise e
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("", response_model=Page[TaskSchema], status_code=200)
async def get_task_list(
        params: Params = Depends(),
        filters: TaskFilter = FilterDepends(TaskFilter),
        repo: Repository = Depends(get_repo),
) -> Page[TaskSchema]:
    """Эндпоинт для получения списка задач"""
    try:
        return await repo.get_task_list(params, filters)
    except HTTPException as e:
        raise e
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")


@router.delete("/{task_id}", status_code=200)
async def delete_task(
    task_id: UUID,
    repo: Repository = Depends(get_repo)):
    """Эндпоинт для удаления задачи по id"""
    try:
        await repo.delete_task(task_id)
    except HTTPException as e:
        raise e
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")

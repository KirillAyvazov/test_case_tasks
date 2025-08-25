from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from src.router.task import router
from src.database.db_connect import create_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield


app = FastAPI(title="Test case 'Task'", lifespan=lifespan)
app.include_router(router)


if __name__ == '__main__':
    uvicorn.run(app)

from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

from src.database.model import Base


engine = create_async_engine('sqlite+aiosqlite:///task.db')


async_sessionmaker = sessionmaker(engine, class_=AsyncSession)
async_session = async_sessionmaker()


async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

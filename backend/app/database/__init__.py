from sqlalchemy.ext.asyncio import ( create_async_engine,AsyncEngine,AsyncSession,async_sessionmaker )
from app.config import settings
from app.database.models import  Base





engine =  create_async_engine(settings.database_url, echo=True)
AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)



async def get_db():
    async with AsyncSession as session:
        try:
            yield session
        finally:
            await session.close()





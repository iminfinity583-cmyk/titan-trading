import asyncio
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI

logger = logging.getLogger(__name__)


async def startup_event():
    logger.info("Initializing Titan Trading Platform...")
    from app.db.database import engine, async_session_factory
    from app.db.redis_cache import redis_client

    async with engine.begin() as conn:
        from app.db.base import Base
        await conn.run_sync(Base.metadata.create_all)
    logger.info("Database tables created")

    await redis_client.init()
    logger.info("Redis connection established")


async def shutdown_event():
    logger.info("Shutting down Titan Trading Platform...")
    from app.db.database import engine
    from app.db.redis_cache import redis_client

    await redis_client.close()
    await engine.dispose()
    logger.info("Connections closed")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await startup_event()
    yield
    await shutdown_event()

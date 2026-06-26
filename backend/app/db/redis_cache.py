import json
import pickle
from typing import Any, Optional, List
from redis.asyncio import Redis, ConnectionPool
from app.core.config import settings


class RedisClient:
    def __init__(self):
        self.pool: Optional[ConnectionPool] = None
        self.client: Optional[Redis] = None

    async def init(self):
        self.pool = ConnectionPool.from_url(
            settings.redis_url,
            max_connections=50,
            decode_responses=False,
        )
        self.client = Redis(connection_pool=self.pool)

    async def close(self):
        if self.client:
            await self.client.aclose()
        if self.pool:
            await self.pool.disconnect()

    async def get(self, key: str) -> Optional[Any]:
        data = await self.client.get(key)
        if data:
            return json.loads(data)
        return None

    async def set(self, key: str, value: Any, expire: int = 300):
        await self.client.set(key, json.dumps(value), ex=expire)

    async def delete(self, key: str):
        await self.client.delete(key)

    async def exists(self, key: str) -> bool:
        return await self.client.exists(key) > 0

    async def expire(self, key: str, seconds: int):
        await self.client.expire(key, seconds)

    async def publish(self, channel: str, message: Any):
        await self.client.publish(channel, json.dumps(message))

    async def subscribe(self, channel: str):
        pubsub = self.client.pubsub()
        await pubsub.subscribe(channel)
        return pubsub

    async def hset(self, name: str, key: str, value: Any):
        await self.client.hset(name, key, json.dumps(value) if not isinstance(value, (str, bytes)) else value)

    async def hget(self, name: str, key: str) -> Optional[Any]:
        data = await self.client.hget(name, key)
        if data:
            try:
                return json.loads(data)
            except (json.JSONDecodeError, TypeError):
                return data
        return None

    async def hgetall(self, name: str) -> dict:
        data = await self.client.hgetall(name)
        result = {}
        for k, v in data.items():
            try:
                result[k.decode() if isinstance(k, bytes) else k] = json.loads(v) if isinstance(v, (bytes, str)) and v.startswith(("{", "[")) else v
            except (json.JSONDecodeError, TypeError):
                result[k.decode() if isinstance(k, bytes) else k] = v.decode() if isinstance(v, bytes) else v
        return result

    async def keys(self, pattern: str) -> List[str]:
        return [k.decode() for k in await self.client.keys(pattern)]

    async def lpush(self, key: str, *values: Any):
        await self.client.lpush(key, *[json.dumps(v) if not isinstance(v, (str, bytes)) else v for v in values])

    async def lrange(self, key: str, start: int, end: int) -> List[Any]:
        data = await self.client.lrange(key, start, end)
        return [json.loads(item) for item in data]

    async def sadd(self, key: str, *members: Any):
        await self.client.sadd(key, *members)

    async def smembers(self, key: str) -> set:
        return await self.client.smembers(key)

    async def incr(self, key: str) -> int:
        return await self.client.incr(key)

    async def cache_market_data(self, symbol: str, data: Any, timeframe: str = "1m"):
        key = f"market:{symbol}:{timeframe}"
        await self.set(key, data, expire=60)

    async def get_cached_market_data(self, symbol: str, timeframe: str = "1m") -> Optional[Any]:
        key = f"market:{symbol}:{timeframe}"
        return await self.get(key)

    async def cache_orderbook(self, symbol: str, data: Any):
        key = f"orderbook:{symbol}"
        await self.set(key, data, expire=5)

    async def get_cached_orderbook(self, symbol: str) -> Optional[Any]:
        key = f"orderbook:{symbol}"
        return await self.get(key)


redis_client = RedisClient()

from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.schemas.watchlist import WatchlistCreate, WatchlistUpdate, WatchlistResponse
from app.core.security import get_current_user
from app.db.redis_cache import redis_client
from datetime import datetime, timezone
import uuid

router = APIRouter(prefix="/watchlists", tags=["Watchlists"])


@router.get("/", response_model=List[WatchlistResponse])
async def get_watchlists(username: str = Depends(get_current_user)):
    keys = await redis_client.keys(f"watchlist:{username}:*")
    watchlists = []
    for key in keys:
        data = await redis_client.hgetall(key)
        if data:
            watchlists.append(WatchlistResponse(
                id=key.split(":")[-1], user_id=username, name=data.get("name", ""),
                symbols=data.get("symbols", []), is_default=data.get("is_default", False),
                sort_order=int(data.get("sort_order", 0)),
                created_at=datetime.now(timezone.utc), updated_at=datetime.now(timezone.utc),
            ))
    return watchlists


@router.post("/", response_model=WatchlistResponse)
async def create_watchlist(watchlist: WatchlistCreate, username: str = Depends(get_current_user)):
    wl_id = str(uuid.uuid4())
    key = f"watchlist:{username}:{wl_id}"
    await redis_client.hset(key, "name", watchlist.name)
    await redis_client.hset(key, "symbols", watchlist.symbols)
    await redis_client.hset(key, "is_default", watchlist.is_default)
    await redis_client.hset(key, "sort_order", 0)
    return WatchlistResponse(
        id=wl_id, user_id=username, name=watchlist.name,
        symbols=watchlist.symbols, is_default=watchlist.is_default,
        sort_order=0, created_at=datetime.now(timezone.utc), updated_at=datetime.now(timezone.utc),
    )

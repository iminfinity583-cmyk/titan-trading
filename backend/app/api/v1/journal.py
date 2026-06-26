from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.schemas.journal import JournalEntryCreate, JournalEntryResponse, JournalStats
from app.services.journal.tracker import trade_journal
from app.core.security import get_current_user
from app.db.redis_cache import redis_client
from datetime import datetime, timezone
import uuid

router = APIRouter(prefix="/journal", tags=["Trade Journal"])


@router.get("/", response_model=List[JournalEntryResponse])
async def get_entries(username: str = Depends(get_current_user)):
    keys = await redis_client.keys(f"journal:{username}:*")
    entries = []
    for key in keys:
        data = await redis_client.hgetall(key)
        if data:
            entries.append(JournalEntryResponse(
                id=key.split(":")[-1], symbol=data.get("symbol", ""),
                direction=data.get("direction", "LONG"),
                entry_price=float(data.get("entry_price", 0)),
                exit_price=float(data.get("exit_price", 0)) if data.get("exit_price") else None,
                quantity=float(data.get("quantity", 0)),
                pnl=float(data.get("pnl", 0)) if data.get("pnl") else None,
                pnl_percent=float(data.get("pnl_percent", 0)) if data.get("pnl_percent") else None,
                strategy=data.get("strategy"), setup_type=data.get("setup_type"),
                trade_rationale=data.get("trade_rationale"),
                mistakes=data.get("mistakes"), lessons_learned=data.get("lessons_learned"),
                emotional_state=data.get("emotional_state"),
                tags=data.get("tags", []), rating=int(data.get("rating", 0)) if data.get("rating") else None,
                entry_date=datetime.now(timezone.utc), created_at=datetime.now(timezone.utc),
            ))
    return entries


@router.post("/", response_model=JournalEntryResponse)
async def create_entry(entry: JournalEntryCreate, username: str = Depends(get_current_user)):
    entry_id = str(uuid.uuid4())
    key = f"journal:{username}:{entry_id}"
    await redis_client.hset(key, "symbol", entry.symbol)
    await redis_client.hset(key, "direction", entry.direction)
    await redis_client.hset(key, "entry_price", entry.entry_price)
    await redis_client.hset(key, "quantity", entry.quantity)
    await redis_client.hset(key, "strategy", entry.strategy or "")
    return JournalEntryResponse(
        id=entry_id, symbol=entry.symbol, direction=entry.direction,
        entry_price=entry.entry_price, quantity=entry.quantity,
        strategy=entry.strategy, setup_type=entry.setup_type,
        entry_date=datetime.now(timezone.utc), created_at=datetime.now(timezone.utc),
        tags=entry.tags or [], rating=entry.rating,
    )

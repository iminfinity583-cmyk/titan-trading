from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.schemas.alert import AlertCreate, AlertUpdate, AlertResponse
from app.core.security import get_current_user
from app.db.redis_cache import redis_client
from datetime import datetime, timezone
import uuid

router = APIRouter(prefix="/alerts", tags=["Alerts"])


@router.get("/", response_model=List[AlertResponse])
async def get_alerts(username: str = Depends(get_current_user)):
    keys = await redis_client.keys(f"alert:{username}:*")
    alerts = []
    for key in keys:
        data = await redis_client.hgetall(key)
        if data:
            alerts.append(AlertResponse(
                id=key.split(":")[-1], user_id=username,
                symbol=data.get("symbol", ""), name=data.get("name"),
                alert_type=data.get("alert_type", "price"), condition=data.get("condition", "above"),
                value=float(data.get("value", 0)), is_active=data.get("is_active", True),
                is_triggered=data.get("is_triggered", False),
                created_at=datetime.now(timezone.utc),
            ))
    return alerts


@router.post("/", response_model=AlertResponse)
async def create_alert(alert: AlertCreate, username: str = Depends(get_current_user)):
    alert_id = str(uuid.uuid4())
    key = f"alert:{username}:{alert_id}"
    await redis_client.hset(key, "symbol", alert.symbol)
    await redis_client.hset(key, "name", alert.name or "")
    await redis_client.hset(key, "alert_type", alert.alert_type)
    await redis_client.hset(key, "condition", alert.condition)
    await redis_client.hset(key, "value", alert.value)
    await redis_client.hset(key, "is_active", True)
    return AlertResponse(
        id=alert_id, user_id=username, symbol=alert.symbol, name=alert.name,
        alert_type=alert.alert_type, condition=alert.condition, value=alert.value,
        is_active=True, is_triggered=False, created_at=datetime.now(timezone.utc),
    )

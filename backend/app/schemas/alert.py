from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class AlertCreate(BaseModel):
    symbol: str
    name: Optional[str] = None
    alert_type: str
    condition: str
    value: float
    secondary_value: Optional[float] = None
    indicator: Optional[str] = None
    timeframe: str = "1d"
    message: Optional[str] = None
    notify_email: bool = False
    notify_sms: bool = False
    notify_push: bool = True
    notify_webhook: Optional[str] = None
    cooldown_minutes: int = 0


class AlertUpdate(BaseModel):
    name: Optional[str] = None
    condition: Optional[str] = None
    value: Optional[float] = None
    is_active: Optional[bool] = None
    notify_email: Optional[bool] = None
    notify_sms: Optional[bool] = None
    notify_push: Optional[bool] = None


class AlertResponse(BaseModel):
    id: str
    user_id: str
    symbol: str
    name: Optional[str]
    alert_type: str
    condition: str
    value: float
    is_active: bool
    is_triggered: bool
    last_triggered_at: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True

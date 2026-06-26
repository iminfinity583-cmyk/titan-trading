from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class WatchlistCreate(BaseModel):
    name: str
    symbols: List[str] = []
    is_default: bool = False


class WatchlistUpdate(BaseModel):
    name: Optional[str] = None
    symbols: Optional[List[str]] = None
    is_default: Optional[bool] = None


class WatchlistResponse(BaseModel):
    id: str
    user_id: str
    name: str
    symbols: List[str]
    is_default: bool
    sort_order: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

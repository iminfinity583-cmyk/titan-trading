from pydantic import BaseModel, Field
from typing import Optional, List, Any
from datetime import datetime


class OrderRequest(BaseModel):
    symbol: str
    side: str  # BUY / SELL
    order_type: str  # MARKET / LIMIT / STOP / etc.
    quantity: float
    price: Optional[float] = None
    stop_price: Optional[float] = None
    limit_price: Optional[float] = None
    time_in_force: str = "DAY"
    iceberg_qty: Optional[float] = None
    trailing_stop_distance: Optional[float] = None
    oco_group_id: Optional[str] = None
    bracket_tp_price: Optional[float] = None
    bracket_sl_price: Optional[float] = None
    strategy_id: Optional[str] = None
    tags: Optional[List[str]] = None
    notes: Optional[str] = None
    is_simulated: bool = False


class OrderResponse(BaseModel):
    id: str
    user_id: str
    account_id: str
    symbol: str
    side: str
    order_type: str
    status: str
    quantity: float
    filled_quantity: float
    price: Optional[float]
    avg_fill_price: Optional[float]
    stop_price: Optional[float]
    limit_price: Optional[float]
    time_in_force: str
    commission: float
    reject_reason: Optional[str]
    created_at: datetime
    updated_at: datetime
    executed_at: Optional[datetime]

    class Config:
        from_attributes = True


class PositionResponse(BaseModel):
    id: str
    symbol: str
    direction: str
    quantity: float
    avg_entry_price: float
    current_price: float
    unrealized_pnl: float
    realized_pnl: float
    total_pnl: float
    pnl_percent: float
    stop_loss: Optional[float]
    take_profit: Optional[float]
    leverage: float
    margin_used: float
    opened_at: datetime
    is_open: bool

    class Config:
        from_attributes = True


class CancelOrderRequest(BaseModel):
    order_id: str


class ModifyOrderRequest(BaseModel):
    order_id: str
    quantity: Optional[float] = None
    price: Optional[float] = None
    stop_price: Optional[float] = None
    limit_price: Optional[float] = None

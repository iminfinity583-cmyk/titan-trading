from pydantic import BaseModel, Field
from typing import Optional, List, Any
from datetime import datetime


class MarketDataRequest(BaseModel):
    symbol: str
    timeframe: str = "1m"
    start: Optional[datetime] = None
    end: Optional[datetime] = None
    limit: int = 100


class OHLCVResponse(BaseModel):
    symbol: str
    timeframe: str
    data: List[dict]
    total: int


class Quote(BaseModel):
    symbol: str
    bid: float
    ask: float
    bid_size: int
    ask_size: int
    last: float
    volume: int
    change: float
    change_pct: float
    timestamp: datetime


class OrderBookLevel(BaseModel):
    price: float
    size: float
    orders: int


class OrderBook(BaseModel):
    symbol: str
    bids: List[OrderBookLevel]
    asks: List[OrderBookLevel]
    timestamp: datetime


class Ticker(BaseModel):
    symbol: str
    name: str
    asset_class: str
    exchange: str
    currency: str
    last_price: float
    change: float
    change_pct: float
    high_24h: float
    low_24h: float
    volume_24h: float
    market_cap: Optional[float]
    bid: float
    ask: float
    open_interest: Optional[float]


class SymbolInfo(BaseModel):
    symbol: str
    name: str
    asset_class: str
    exchange: str
    currency: str
    sector: Optional[str]
    industry: Optional[str]
    tick_size: float
    lot_size: float
    min_notional: float
    shortable: bool
    options_available: bool
    futures_available: bool
    metadata: dict

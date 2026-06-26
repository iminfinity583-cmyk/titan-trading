from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class HeatmapRequest(BaseModel):
    asset_class: str = "equity"
    sector: Optional[str] = None
    exchange: Optional[str] = None


class HeatmapResponse(BaseModel):
    data: List[dict]
    min_change: float
    max_change: float
    timestamp: datetime


class ScannerRequest(BaseModel):
    asset_class: str = "equity"
    scan_type: str  # gainers, losers, most_active, gap_up, gap_down, new_high, new_low
    limit: int = 50
    exchange: Optional[str] = None
    market_cap_min: Optional[float] = None
    market_cap_max: Optional[float] = None
    price_min: Optional[float] = None
    price_max: Optional[float] = None
    volume_min: Optional[float] = None


class ScreenerRequest(BaseModel):
    asset_class: str = "equity"
    conditions: List[dict]  # List of filter conditions
    limit: int = 100
    sort_by: Optional[str] = None
    sort_order: str = "desc"


class EconomicCalendarItem(BaseModel):
    id: str
    event: str
    country: str
    date: datetime
    importance: str  # LOW, MEDIUM, HIGH
    previous: Optional[str]
    forecast: Optional[str]
    actual: Optional[str]
    impact: Optional[str]
    currency: str


class NewsItem(BaseModel):
    id: str
    headline: str
    summary: str
    source: str
    url: str
    symbols: List[str]
    sentiment: Optional[float]
    published_at: datetime
    categories: List[str]

from pydantic import BaseModel, Field
from typing import Optional, List, Any
from datetime import datetime


class TechnicalIndicatorRequest(BaseModel):
    symbol: str
    indicators: List[str]  # SMA, EMA, RSI, MACD, BB, etc.
    timeframe: str = "1d"
    period: int = 14
    params: Optional[dict] = None


class TechnicalIndicatorResponse(BaseModel):
    symbol: str
    timeframe: str
    indicators: dict
    timestamp: datetime


class SMCRequest(BaseModel):
    symbol: str
    timeframe: str = "1h"
    detect_order_blocks: bool = True
    detect_fvg: bool = True
    detect_liquidity: bool = True
    detect_market_structure: bool = True
    detect_premium_discount: bool = True


class SMCResponse(BaseModel):
    symbol: str
    timeframe: str
    order_blocks: List[dict]
    fair_value_gaps: List[dict]
    liquidity_zones: List[dict]
    market_structure: dict
    premium_discount_zones: List[dict]
    breaker_blocks: List[dict]
    mitigation_blocks: List[dict]
    timestamp: datetime


class VolumeProfileRequest(BaseModel):
    symbol: str
    timeframe: str = "1d"
    value_area_pct: float = 70


class VolumeProfileResponse(BaseModel):
    symbol: str
    timeframe: str
    value_area_high: float
    value_area_low: float
    poc_price: float  # Point of Control
    volume_distribution: List[dict]
    timestamp: datetime


class MarketProfileResponse(BaseModel):
    symbol: str
    timeframe: str
    initial_balance: tuple
    value_area: tuple
    poc: float
    market_type: str  # Trending, Trading Range, etc.
    tpo_count: int
    letter_pattern: str
    timestamp: datetime


class OrderFlowResponse(BaseModel):
    symbol: str
    bids_volume: float
    asks_volume: float
    delta: float
    cumulative_delta: float
    imbalances: List[dict]
    footprints: List[dict]
    timestamp: datetime

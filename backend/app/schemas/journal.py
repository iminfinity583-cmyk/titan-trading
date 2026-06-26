from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class JournalEntryCreate(BaseModel):
    symbol: str
    direction: str
    entry_price: float
    exit_price: Optional[float] = None
    quantity: float
    strategy: Optional[str] = None
    setup_type: Optional[str] = None
    market_structure: Optional[str] = None
    smc_concepts: Optional[dict] = None
    trade_rationale: Optional[str] = None
    mistakes: Optional[str] = None
    lessons_learned: Optional[str] = None
    emotional_state: Optional[str] = None
    tags: Optional[List[str]] = None
    rating: Optional[int] = None


class JournalEntryResponse(BaseModel):
    id: str
    symbol: str
    direction: str
    entry_price: float
    exit_price: Optional[float]
    quantity: float
    pnl: Optional[float]
    pnl_percent: Optional[float]
    strategy: Optional[str]
    setup_type: Optional[str]
    trade_rationale: Optional[str]
    mistakes: Optional[str]
    lessons_learned: Optional[str]
    emotional_state: Optional[str]
    tags: List[str]
    rating: Optional[int]
    entry_date: datetime
    exit_date: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True


class JournalStats(BaseModel):
    total_trades: int
    winning_trades: int
    losing_trades: int
    win_rate: float
    profit_factor: float
    total_pnl: float
    avg_win: float
    avg_loss: float
    largest_win: float
    largest_loss: float
    avg_duration: str
    best_strategy: Optional[str]
    best_setup: Optional[str]
    consecutive_wins: int
    consecutive_losses: int
    monthly_pnl: List[dict]
    emotional_distribution: dict

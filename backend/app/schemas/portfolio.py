from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class PortfolioSummary(BaseModel):
    total_value: float
    cash_balance: float
    invested: float
    unrealized_pnl: float
    realized_pnl: float
    total_pnl: float
    total_return_pct: float
    daily_pnl: float
    daily_return_pct: float
    monthly_pnl: float
    yearly_pnl: float
    buying_power: float
    margin_used: float
    positions_count: int
    currency: str


class PortfolioAllocation(BaseModel):
    by_asset_class: dict
    by_sector: dict
    by_symbol: dict
    by_currency: dict


class PortfolioRisk(BaseModel):
    var_95: float  # Value at Risk 95%
    var_99: float
    beta: float
    alpha: float
    sharpe_ratio: float
    sortino_ratio: float
    max_drawdown: float
    max_drawdown_pct: float
    volatility: float
    correlation_matrix: dict
    concentration_risk: float
    diversification_score: float

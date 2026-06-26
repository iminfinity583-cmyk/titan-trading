from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class RiskLimits(BaseModel):
    max_position_size: float = 100000
    max_leverage: float = 10
    max_daily_loss: float = 50000
    max_drawdown_pct: float = 20
    max_open_positions: int = 20
    min_stop_loss_distance: float = 0.5  # percent
    max_correlation_exposure: float = 0.3
    max_sector_exposure: float = 0.4
    max_single_position_pct: float = 10  # percent of portfolio


class RiskMetrics(BaseModel):
    var_95: float
    var_99: float
    expected_shortfall: float
    beta: float
    alpha: float
    sharpe_ratio: float
    sortino_ratio: float
    calmar_ratio: float
    max_drawdown: float
    current_drawdown: float
    volatility: float
    skewness: float
    kurtosis: float
    tail_ratio: float
    gain_to_pain_ratio: float
    profit_factor: float
    win_rate: float
    avg_win: float
    avg_loss: float
    expectancy: float
    risk_of_ruin: float


class RiskAlert(BaseModel):
    id: str
    alert_type: str
    severity: str  # LOW, MEDIUM, HIGH, CRITICAL
    message: str
    metric: str
    current_value: float
    threshold: float
    timestamp: datetime
    acknowledged: bool

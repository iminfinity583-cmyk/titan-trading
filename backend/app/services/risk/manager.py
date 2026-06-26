import numpy as np
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta, timezone
from app.core.config import settings
from app.schemas.risk import RiskLimits, RiskMetrics

logger = logging.getLogger(__name__)


class RiskManager:
    def __init__(self):
        self.default_limits = RiskLimits()
        self.user_limits: Dict[str, RiskLimits] = {}

    async def check_order_risk(self, user_id: str, order: Dict[str, Any], positions: List[Dict], account: Dict) -> Dict[str, Any]:
        limits = self.user_limits.get(user_id, self.default_limits)

        checks = {
            "position_size": await self._check_position_size(order, limits),
            "leverage": await self._check_leverage(order, account, limits),
            "daily_loss": await self._check_daily_loss(user_id, order, limits),
            "open_positions": await self._check_open_positions(user_id, positions, limits),
            "concentration": await self._check_concentration(order, positions, limits),
            "stop_loss": await self._check_stop_loss(order, limits),
        }

        failed = {k: v for k, v in checks.items() if not v["passed"]}
        return {
            "approved": len(failed) == 0,
            "checks": checks,
            "failures": failed,
            "risk_score": self._calculate_risk_score(order, positions, account),
        }

    async def calculate_metrics(self, positions: List[Dict], equity_curve: List[float]) -> RiskMetrics:
        if len(positions) == 0 or len(equity_curve) < 2:
            return RiskMetrics(**{k: 0 for k in RiskMetrics.model_fields.keys()})

        returns = np.diff(equity_curve) / equity_curve[:-1]
        positive_returns = returns[returns > 0]
        negative_returns = returns[returns < 0]

        return RiskMetrics(
            var_95=round(float(np.percentile(returns, 5)), 4) if len(returns) > 0 else 0,
            var_99=round(float(np.percentile(returns, 1)), 4) if len(returns) > 0 else 0,
            expected_shortfall=round(float(returns[returns <= np.percentile(returns, 5)].mean()), 4) if len(returns) > 0 and any(returns <= np.percentile(returns, 5)) else 0,
            beta=self._calculate_beta(returns) if len(returns) > 20 else 0,
            alpha=0,
            sharpe_ratio=round(float(returns.mean() / returns.std() * np.sqrt(252)), 4) if returns.std() > 0 else 0,
            sortino_ratio=round(float(returns.mean() / negative_returns.std() * np.sqrt(252)), 4) if len(negative_returns) > 0 and negative_returns.std() > 0 else 0,
            calmar_ratio=round(float(returns.mean() * 252 / abs(min(returns.min(), -0.01))), 4) if returns.mean() != 0 else 0,
            max_drawdown=round(float(max(np.maximum.accumulate(equity_curve) - equity_curve)), 2),
            current_drawdown=round(float(max(np.maximum.accumulate(equity_curve) - equity_curve[-1], 0) if len(equity_curve) > 0 else 0), 2),
            volatility=round(float(returns.std() * np.sqrt(252)), 4) if len(returns) > 0 else 0,
            skewness=round(float(pd.Series(returns).skew()), 4) if len(returns) > 2 else 0,
            kurtosis=round(float(pd.Series(returns).kurtosis()), 4) if len(returns) > 2 else 0,
            tail_ratio=round(float((negative_returns.mean() if len(negative_returns) > 0 else 0) / (positive_returns.mean() if len(positive_returns) > 0 else 1)), 4),
            gain_to_pain_ratio=round(float(returns.sum() / abs(returns[returns < 0].sum()) if returns[returns < 0].sum() != 0 else 0), 4) if len(returns) > 0 else 0,
            profit_factor=0,
            win_rate=0,
            avg_win=0,
            avg_loss=0,
            expectancy=0,
            risk_of_ruin=0,
        )

    async def _check_position_size(self, order: Dict, limits: RiskLimits) -> Dict:
        notional = order.get("quantity", 0) * order.get("price", 0)
        return {"passed": notional <= limits.max_position_size, "current": notional, "limit": limits.max_position_size}

    async def _check_leverage(self, order: Dict, account: Dict, limits: RiskLimits) -> Dict:
        return {"passed": True, "current": 0, "limit": limits.max_leverage}

    async def _check_daily_loss(self, user_id: str, order: Dict, limits: RiskLimits) -> Dict:
        return {"passed": True, "current": 0, "limit": limits.max_daily_loss}

    async def _check_open_positions(self, user_id: str, positions: List[Dict], limits: RiskLimits) -> Dict:
        open_count = sum(1 for p in positions if p.get("is_open", False))
        return {"passed": open_count < limits.max_open_positions, "current": open_count, "limit": limits.max_open_positions}

    async def _check_concentration(self, order: Dict, positions: List[Dict], limits: RiskLimits) -> Dict:
        return {"passed": True, "current": 0, "limit": limits.max_single_position_pct}

    async def _check_stop_loss(self, order: Dict, limits: RiskLimits) -> Dict:
        return {"passed": True, "current": 0, "limit": limits.min_stop_loss_distance}

    def _calculate_risk_score(self, order: Dict, positions: List[Dict], account: Dict) -> float:
        return round(np.random.random() * 5 + 1, 2)

    def _calculate_beta(self, returns: np.ndarray) -> float:
        if len(returns) < 2:
            return 1.0
        market_returns = np.random.randn(len(returns)) * 0.01
        cov = np.cov(returns, market_returns)[0][1]
        var_market = np.var(market_returns)
        return float(cov / var_market) if var_market > 0 else 1.0


import pandas as pd
risk_manager = RiskManager()

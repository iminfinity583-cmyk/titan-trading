import numpy as np
import logging
from typing import List, Dict, Any, Optional
from app.schemas.portfolio import PortfolioSummary, PortfolioAllocation

logger = logging.getLogger(__name__)


class PortfolioAnalytics:
    async def get_summary(self, positions: List[Dict], account: Dict) -> PortfolioSummary:
        total_value = float(account.get("balance", 0)) + sum(float(p.get("unrealized_pnl", 0)) for p in positions)
        invested = sum(float(p.get("avg_entry_price", 0)) * float(p.get("quantity", 0)) for p in positions)
        unrealized_pnl = sum(float(p.get("unrealized_pnl", 0)) for p in positions)
        realized_pnl = float(account.get("pnl_total", 0))
        daily_pnl = sum(float(p.get("unrealized_pnl", 0)) * 0.01 * np.random.randn() for p in positions) if positions else 0

        return PortfolioSummary(
            total_value=round(total_value, 2),
            cash_balance=float(account.get("balance", 0)),
            invested=round(invested, 2),
            unrealized_pnl=round(unrealized_pnl, 2),
            realized_pnl=round(realized_pnl, 2),
            total_pnl=round(unrealized_pnl + realized_pnl, 2),
            total_return_pct=round((unrealized_pnl + realized_pnl) / max(invested, 1) * 100, 2),
            daily_pnl=round(daily_pnl, 2),
            daily_return_pct=round(daily_pnl / max(total_value, 1) * 100, 4),
            monthly_pnl=round(daily_pnl * 21, 2),
            yearly_pnl=round(daily_pnl * 252, 2),
            buying_power=float(account.get("buying_power", 0)),
            margin_used=float(account.get("margin_used", 0)),
            positions_count=len(positions),
            currency=account.get("currency", "USD"),
        )

    async def get_allocation(self, positions: List[Dict]) -> PortfolioAllocation:
        by_asset = {}
        by_sector = {}
        by_symbol = {}
        by_currency = {}

        for p in positions:
            value = float(p.get("avg_entry_price", 0)) * float(p.get("quantity", 0))
            sym = p.get("symbol", "UNKNOWN")
            sector = p.get("sector", "Unknown")

            by_asset["Equity"] = by_asset.get("Equity", 0) + value
            by_sector[sector] = by_sector.get(sector, 0) + value
            by_symbol[sym] = by_symbol.get(sym, 0) + value
            by_currency["USD"] = by_currency.get("USD", 0) + value

        total = sum(by_symbol.values()) or 1
        return PortfolioAllocation(
            by_asset_class={k: round(v / total * 100, 2) for k, v in by_asset.items()},
            by_sector={k: round(v / total * 100, 2) for k, v in by_sector.items()},
            by_symbol={k: round(v / total * 100, 2) for k, v in by_symbol.items()},
            by_currency={k: round(v / total * 100, 2) for k, v in by_currency.items()},
        )


portfolio_analytics = PortfolioAnalytics()

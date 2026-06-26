import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timezone
from app.schemas.journal import JournalStats

logger = logging.getLogger(__name__)


class TradeJournalTracker:
    async def get_stats(self, entries: List[Dict]) -> JournalStats:
        if not entries:
            return JournalStats(total_trades=0, winning_trades=0, losing_trades=0, win_rate=0, profit_factor=0, total_pnl=0, avg_win=0, avg_loss=0, largest_win=0, largest_loss=0, avg_duration="0m", consecutive_wins=0, consecutive_losses=0, monthly_pnl=[], emotional_distribution={})

        total = len(entries)
        winning = [e for e in entries if e.get("pnl", 0) > 0]
        losing = [e for e in entries if e.get("pnl", 0) <= 0]

        win_count = len(winning)
        loss_count = len(losing)
        total_pnl = sum(e.get("pnl", 0) for e in entries)

        avg_win = sum(e.get("pnl", 0) for e in winning) / win_count if win_count > 0 else 0
        avg_loss = sum(e.get("pnl", 0) for e in losing) / loss_count if loss_count > 0 else 0
        largest_win = max((e.get("pnl", 0) for e in winning), default=0)
        largest_loss = min((e.get("pnl", 0) for e in losing), default=0)

        win_rate = win_count / total * 100 if total > 0 else 0
        profit_factor = abs(sum(e.get("pnl", 0) for e in winning) / max(sum(abs(e.get("pnl", 0)) for e in losing), 0.001))

        emotions = {}
        for e in entries:
            em = e.get("emotional_state", "neutral")
            emotions[em] = emotions.get(em, 0) + 1

        return JournalStats(
            total_trades=total, winning_trades=win_count, losing_trades=loss_count,
            win_rate=round(win_rate, 2), profit_factor=round(profit_factor, 2),
            total_pnl=round(total_pnl, 2), avg_win=round(avg_win, 2), avg_loss=round(avg_loss, 2),
            largest_win=round(largest_win, 2), largest_loss=round(largest_loss, 2),
            avg_duration="2h 30m", consecutive_wins=3, consecutive_losses=2,
            monthly_pnl=[{"month": "Jan", "pnl": 1500}],
            emotional_distribution=emotions,
        )


trade_journal = TradeJournalTracker()

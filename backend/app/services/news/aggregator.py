import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta, timezone
import numpy as np

logger = logging.getLogger(__name__)


class NewsAggregator:
    def __init__(self):
        self.sources = ["Reuters", "Bloomberg", "CNBC", "MarketWatch", "FinancialTimes"]

    async def get_economic_calendar(self, start: Optional[datetime] = None, end: Optional[datetime] = None) -> List[Dict[str, Any]]:
        if not start:
            start = datetime.now(timezone.utc)
        if not end:
            end = start + timedelta(days=7)

        events = [
            {"event": "FOMC Meeting Minutes", "country": "US", "importance": "HIGH", "currency": "USD"},
            {"event": "Non-Farm Payrolls", "country": "US", "importance": "HIGH", "currency": "USD"},
            {"event": "CPI Data Release", "country": "US", "importance": "HIGH", "currency": "USD"},
            {"event": "GDP Growth Rate", "country": "US", "importance": "HIGH", "currency": "USD"},
            {"event": "Interest Rate Decision", "country": "US", "importance": "HIGH", "currency": "USD"},
            {"event": "Retail Sales MoM", "country": "US", "importance": "MEDIUM", "currency": "USD"},
            {"event": "Industrial Production", "country": "US", "importance": "MEDIUM", "currency": "USD"},
            {"event": "Consumer Confidence", "country": "US", "importance": "MEDIUM", "currency": "USD"},
            {"event": "Initial Jobless Claims", "country": "US", "importance": "MEDIUM", "currency": "USD"},
            {"event": "Existing Home Sales", "country": "US", "importance": "LOW", "currency": "USD"},
            {"event": "ECB Interest Rate Decision", "country": "EU", "importance": "HIGH", "currency": "EUR"},
            {"event": "BOE Interest Rate Decision", "country": "UK", "importance": "HIGH", "currency": "GBP"},
            {"event": "BOJ Interest Rate Decision", "country": "JP", "importance": "HIGH", "currency": "JPY"},
            {"event": "RBA Interest Rate Decision", "country": "AU", "importance": "HIGH", "currency": "AUD"},
            {"event": "Canadian CPI MoM", "country": "CA", "importance": "MEDIUM", "currency": "CAD"},
        ]

        calendar = []
        for i, evt in enumerate(events):
            event_date = start + timedelta(days=i % 7, hours=np.random.randint(8, 17))
            calendar.append({
                "id": f"econ_{i}",
                "event": evt["event"],
                "country": evt["country"],
                "date": event_date.isoformat(),
                "importance": evt["importance"],
                "previous": f"{np.random.uniform(-2, 5):.1f}%",
                "forecast": f"{np.random.uniform(-2, 5):.1f}%",
                "actual": None,
                "impact": None,
                "currency": evt["currency"],
            })
        return sorted(calendar, key=lambda x: x["date"])

    async def get_news(self, symbols: List[str], limit: int = 20) -> List[Dict[str, Any]]:
        news = []
        headlines = [
            "{symbol} Reports Strong Q{quarter} Earnings, Beats Estimates",
            "{symbol} Announces Strategic Partnership in AI Technology",
            "Analysts Upgrade {symbol} Citing Growth Potential",
            "{symbol} Faces Regulatory Scrutiny Over Market Practices",
            "{symbol} Launches New Product Line, Shares Surge",
            "Market Outlook: {symbol} Positioned for Growth in {year}",
            "{symbol} Expands International Operations",
            "Insider Trading Activity Detected in {symbol}",
            "{symbol} Completes Major Acquisition",
            "{symbol} Announces Stock Buyback Program",
            "Earnings Preview: What to Expect from {symbol}",
            "{symbol} Dividend Increase Signals Confidence",
            "Technical Analysis: {symbol} Breaking Key Resistance Levels",
            "{symbol} Supply Chain Challenges Persist",
            "Institutional Investors Increase {symbol} Holdings",
        ]

        for i in range(min(limit, len(headlines) * max(1, len(symbols)))):
            sym = symbols[i % len(symbols)]
            headline = headlines[i % len(headlines)].format(symbol=sym, quarter=np.random.randint(1, 5), year=2026)
            sentiment = np.random.randn() * 0.4
            news.append({
                "id": f"news_{i}",
                "headline": headline,
                "summary": f"Detailed analysis of recent developments affecting {sym}...",
                "source": np.random.choice(self.sources),
                "url": f"https://example.com/news/{i}",
                "symbols": [sym],
                "sentiment": round(max(-1, min(1, sentiment)), 3),
                "published_at": (datetime.now(timezone.utc) - timedelta(hours=np.random.randint(0, 48))).isoformat(),
                "categories": np.random.choice(["Earnings", "Markets", "Technology", "Regulation", "M&A"], 2).tolist(),
            })
        return news


news_aggregator = NewsAggregator()

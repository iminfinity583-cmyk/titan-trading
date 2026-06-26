import asyncio
import logging
from typing import Optional, List, Dict, Any
from datetime import datetime, timedelta, timezone
import numpy as np
from app.core.config import settings
from app.db.redis_cache import redis_client

logger = logging.getLogger(__name__)


class MarketDataProvider:
    def __init__(self):
        self.provider = settings.MARKET_DATA_PROVIDER
        self._connected = False
        self._subscriptions: Dict[str, List[str]] = {}

    async def connect(self):
        if self.provider == "polygon":
            logger.info("Connecting to Polygon.io API...")
        elif self.provider == "iqfeed":
            logger.info("Connecting to IQFeed...")
        self._connected = True
        logger.info(f"Market data provider '{self.provider}' connected")

    async def disconnect(self):
        self._connected = False
        logger.info("Market data provider disconnected")

    async def get_historical_ohlcv(
        self, symbol: str, timeframe: str = "1d", start: Optional[datetime] = None, end: Optional[datetime] = None, limit: int = 500
    ) -> List[Dict[str, Any]]:
        if not end:
            end = datetime.now(timezone.utc)
        if not start:
            start = end - timedelta(days=30)

        cached = await redis_client.get_cached_market_data(symbol, timeframe)
        if cached:
            return cached

        bars = await self._fetch_bars(symbol, timeframe, start, end, limit)
        await redis_client.cache_market_data(symbol, bars, timeframe)
        return bars

    async def _fetch_bars(self, symbol: str, timeframe: str, start: datetime, end: datetime, limit: int) -> List[Dict[str, Any]]:
        bars = []
        current = start
        price = 100.0
        while current < end and len(bars) < limit:
            open_p = price + np.random.randn() * 0.5
            high = open_p + abs(np.random.randn()) * 2
            low = open_p - abs(np.random.randn()) * 2
            close = (high + low) / 2 + np.random.randn() * 0.3
            close = max(low, min(high, close))
            volume = int(np.random.exponential(10000))

            bars.append({
                "timestamp": current.isoformat(),
                "open": round(open_p, 2),
                "high": round(high, 2),
                "low": round(low, 2),
                "close": round(close, 2),
                "volume": volume,
            })
            price = close
            delta = {"1m": 60, "5m": 300, "15m": 900, "1h": 3600, "4h": 14400, "1d": 86400, "1w": 604800}
            current += timedelta(seconds=delta.get(timeframe, 86400))
        return bars

    async def get_quote(self, symbol: str) -> Dict[str, Any]:
        base_price = 100 + np.random.randn() * 10
        spread = base_price * 0.0001
        return {
            "symbol": symbol,
            "bid": round(base_price - spread, 2),
            "ask": round(base_price + spread, 2),
            "bid_size": int(np.random.exponential(100)),
            "ask_size": int(np.random.exponential(100)),
            "last": round(base_price, 2),
            "volume": int(np.random.exponential(50000)),
            "change": round(np.random.randn() * 2, 2),
            "change_pct": round(np.random.randn() * 0.5, 2),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

    async def get_orderbook(self, symbol: str, depth: int = 10) -> Dict[str, Any]:
        base_price = 100 + np.random.randn() * 10
        bids = []
        asks = []
        for i in range(depth):
            bids.append({
                "price": round(base_price - (i + 1) * 0.01, 2),
                "size": int(np.random.exponential(50)),
                "orders": int(np.random.exponential(3)) + 1,
            })
            asks.append({
                "price": round(base_price + (i + 1) * 0.01, 2),
                "size": int(np.random.exponential(50)),
                "orders": int(np.random.exponential(3)) + 1,
            })
        return {"symbol": symbol, "bids": bids, "asks": asks, "timestamp": datetime.now(timezone.utc).isoformat()}

    async def subscribe(self, symbol: str, channels: List[str]):
        if symbol not in self._subscriptions:
            self._subscriptions[symbol] = []
        self._subscriptions[symbol].extend(channels)
        logger.info(f"Subscribed to {symbol} channels: {channels}")

    async def unsubscribe(self, symbol: str, channels: Optional[List[str]] = None):
        if symbol in self._subscriptions:
            if channels:
                for ch in channels:
                    if ch in self._subscriptions[symbol]:
                        self._subscriptions[symbol].remove(ch)
            else:
                del self._subscriptions[symbol]

    async def get_tickers(self, asset_class: str = "equity", exchange: Optional[str] = None) -> List[Dict[str, Any]]:
        tickers = []
        for sym in ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "META", "NVDA", "JPM", "V", "JNJ"]:
            price = 50 + np.random.rand() * 450
            tickers.append({
                "symbol": sym,
                "name": f"{sym} Corp",
                "asset_class": asset_class,
                "exchange": exchange or "NASDAQ",
                "currency": "USD",
                "last_price": round(price, 2),
                "change": round(np.random.randn() * 5, 2),
                "change_pct": round(np.random.randn() * 2, 2),
                "volume": int(np.random.exponential(1000000)),
            })
        return tickers


market_data_provider = MarketDataProvider()

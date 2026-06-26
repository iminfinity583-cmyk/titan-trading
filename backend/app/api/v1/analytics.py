from fastapi import APIRouter, Depends, Query
from typing import List, Optional
from app.schemas.analytics import HeatmapRequest, HeatmapResponse, ScannerRequest, ScreenerRequest
from app.services.market_data.provider import market_data_provider
from app.core.security import get_current_user
from datetime import datetime, timezone
import numpy as np

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.post("/heatmap", response_model=HeatmapResponse)
async def get_heatmap(request: HeatmapRequest, username: str = Depends(get_current_user)):
    tickers = await market_data_provider.get_tickers(request.asset_class, request.sector)
    data = [{"symbol": t["symbol"], "change_pct": t["change_pct"], "volume": t["volume"]} for t in tickers]
    changes = [t["change_pct"] for t in tickers]
    return HeatmapResponse(data=data, min_change=min(changes) if changes else 0, max_change=max(changes) if changes else 0, timestamp=datetime.now(timezone.utc))


@router.post("/scanner")
async def scan_markets(request: ScannerRequest, username: str = Depends(get_current_user)):
    tickers = await market_data_provider.get_tickers(request.asset_class, request.exchange)
    tickers.sort(key=lambda t: t.get("change_pct", 0), reverse=(request.scan_type == "gainers"))
    return tickers[:request.limit]


@router.post("/screener")
async def screen_markets(request: ScreenerRequest, username: str = Depends(get_current_user)):
    tickers = await market_data_provider.get_tickers(request.asset_class)
    return tickers[:request.limit]

from fastapi import APIRouter, Query, Depends
from typing import Optional, List
from datetime import datetime
from app.services.market_data.provider import market_data_provider
from app.schemas.market import OHLCVResponse, Quote, OrderBook, Ticker, SymbolInfo

router = APIRouter(prefix="/market", tags=["Market Data"])


@router.get("/ohlcv/{symbol}", response_model=OHLCVResponse)
async def get_ohlcv(
    symbol: str,
    timeframe: str = Query("1d", description="Timeframe: 1m,5m,15m,1h,4h,1d,1w"),
    start: Optional[datetime] = None,
    end: Optional[datetime] = None,
    limit: int = Query(100, le=1000),
):
    data = await market_data_provider.get_historical_ohlcv(symbol, timeframe, start, end, limit)
    return OHLCVResponse(symbol=symbol, timeframe=timeframe, data=data, total=len(data))


@router.get("/quote/{symbol}", response_model=Quote)
async def get_quote(symbol: str):
    data = await market_data_provider.get_quote(symbol)
    return Quote(**data)


@router.get("/orderbook/{symbol}", response_model=OrderBook)
async def get_orderbook(symbol: str, depth: int = Query(10, le=50)):
    data = await market_data_provider.get_orderbook(symbol, depth)
    return OrderBook(**data)


@router.get("/tickers", response_model=List[Ticker])
async def get_tickers(asset_class: str = "equity", exchange: Optional[str] = None):
    data = await market_data_provider.get_tickers(asset_class, exchange)
    return [Ticker(**t) for t in data]

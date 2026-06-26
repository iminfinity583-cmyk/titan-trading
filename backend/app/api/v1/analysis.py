from fastapi import APIRouter, Depends
from typing import List
from app.schemas.analysis import SMCRequest, SMCResponse, VolumeProfileRequest, VolumeProfileResponse, MarketProfileResponse, OrderFlowResponse, TechnicalIndicatorRequest, TechnicalIndicatorResponse
from app.services.analytics.smc import smc_analyzer
from app.services.analytics.volume_profile import volume_profile_analyzer
from app.services.analytics.market_profile import market_profile_analyzer
from app.services.analytics.order_flow import order_flow_analyzer
from app.services.analytics.indicators import indicators
from app.services.market_data.provider import market_data_provider
from app.core.security import get_current_user
from datetime import datetime, timezone

router = APIRouter(prefix="/analysis", tags=["Analysis"])


@router.post("/smc", response_model=SMCResponse)
async def analyze_smc(request: SMCRequest, username: str = Depends(get_current_user)):
    ohlcv = await market_data_provider.get_historical_ohlcv(request.symbol, request.timeframe, limit=200)
    result = smc_analyzer.analyze(ohlcv)
    return SMCResponse(symbol=request.symbol, timeframe=request.timeframe, **result, timestamp=datetime.now(timezone.utc))


@router.post("/volume-profile", response_model=VolumeProfileResponse)
async def analyze_volume_profile(request: VolumeProfileRequest, username: str = Depends(get_current_user)):
    ohlcv = await market_data_provider.get_historical_ohlcv(request.symbol, request.timeframe, limit=100)
    result = volume_profile_analyzer.analyze(ohlcv, request.value_area_pct)
    return VolumeProfileResponse(symbol=request.symbol, timeframe=request.timeframe, **result, timestamp=datetime.now(timezone.utc))


@router.post("/market-profile", response_model=MarketProfileResponse)
async def analyze_market_profile(request: VolumeProfileRequest, username: str = Depends(get_current_user)):
    ohlcv = await market_data_provider.get_historical_ohlcv(request.symbol, request.timeframe, limit=26)
    result = market_profile_analyzer.analyze(ohlcv, request.timeframe)
    return MarketProfileResponse(symbol=request.symbol, timeframe=request.timeframe, **result)


@router.post("/order-flow", response_model=OrderFlowResponse)
async def analyze_order_flow(request: VolumeProfileRequest, username: str = Depends(get_current_user)):
    ohlcv = await market_data_provider.get_historical_ohlcv(request.symbol, request.timeframe, limit=50)
    result = order_flow_analyzer.analyze(ohlcv)
    return OrderFlowResponse(symbol=request.symbol, timeframe=request.timeframe, **result, timestamp=datetime.now(timezone.utc))


@router.post("/indicators", response_model=TechnicalIndicatorResponse)
async def get_indicators(request: TechnicalIndicatorRequest, username: str = Depends(get_current_user)):
    ohlcv = await market_data_provider.get_historical_ohlcv(request.symbol, request.timeframe, limit=300)
    result = indicators.compute_all(ohlcv, request.indicators, request.params)
    return TechnicalIndicatorResponse(symbol=request.symbol, timeframe=request.timeframe, indicators=result, timestamp=datetime.now(timezone.utc))

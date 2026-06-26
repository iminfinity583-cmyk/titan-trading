from fastapi import APIRouter, Depends, Query
from typing import List, Optional
from app.schemas.analytics import EconomicCalendarItem, NewsItem
from app.services.news.aggregator import news_aggregator
from app.services.ai.sentiment import sentiment_analyzer
from app.core.security import get_current_user
from datetime import datetime

router = APIRouter(prefix="/news", tags=["News & Calendar"])


@router.get("/calendar", response_model=List[EconomicCalendarItem])
async def get_economic_calendar(username: str = Depends(get_current_user)):
    events = await news_aggregator.get_economic_calendar()
    return [EconomicCalendarItem(**e) for e in events]


@router.get("/headlines", response_model=List[NewsItem])
async def get_news(symbols: str = Query("SPY,AAPL"), limit: int = Query(20, le=100), username: str = Depends(get_current_user)):
    symbol_list = [s.strip() for s in symbols.split(",")]
    news = await news_aggregator.get_news(symbol_list, limit)
    return [NewsItem(**n) for n in news]


@router.post("/sentiment")
async def analyze_sentiment(symbols: str = "SPY,AAPL", username: str = Depends(get_current_user)):
    symbol_list = [s.strip() for s in symbols.split(",")]
    results = []
    for sym in symbol_list:
        result = await sentiment_analyzer.analyze_symbol_sentiment(sym)
        results.append(result)
    return results

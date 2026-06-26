from pydantic import BaseModel, Field
from typing import Optional, List, Any
from datetime import datetime


class AITradeSignalResponse(BaseModel):
    id: str
    symbol: str
    signal_type: str
    confidence_score: float
    entry_price: Optional[float]
    target_price: Optional[float]
    stop_loss: Optional[float]
    timeframe: Optional[str]
    strategy: Optional[str]
    model_name: Optional[str]
    xai_explanation: Optional[dict]
    risk_score: Optional[float]
    created_at: datetime

    class Config:
        from_attributes = True


class AIPredictionRequest(BaseModel):
    symbol: str
    timeframe: str = "1d"
    prediction_horizon: int = 5  # periods ahead
    include_indicators: bool = True
    include_sentiment: bool = False


class AIPredictionResponse(BaseModel):
    symbol: str
    timeframe: str
    predictions: List[dict]
    confidence_intervals: dict
    feature_importance: dict
    model_performance: dict
    timestamp: datetime


class SentimentRequest(BaseModel):
    symbols: List[str]
    sources: List[str] = ["news", "social_media", "earnings"]


class SentimentResponse(BaseModel):
    symbol: str
    overall_score: float  # -1 to 1
    news_sentiment: Optional[float]
    social_media_sentiment: Optional[float]
    earnings_sentiment: Optional[float]
    mentions_count: int
    trending: bool
    sources: dict
    timestamp: datetime


class AIAssistantRequest(BaseModel):
    message: str
    context: Optional[dict] = None
    conversation_id: Optional[str] = None


class AIAssistantResponse(BaseModel):
    message: str
    conversation_id: str
    actions: Optional[List[dict]] = None
    data: Optional[Any] = None

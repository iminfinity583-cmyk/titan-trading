from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.schemas.ai import AITradeSignalResponse, AIPredictionRequest, AIPredictionResponse, SentimentRequest, SentimentResponse, AIAssistantRequest, AIAssistantResponse
from app.services.ai.models import ai_model
from app.services.ai.sentiment import sentiment_analyzer
from app.services.ai.assistant import assistant
from app.services.market_data.provider import market_data_provider
from app.core.security import get_current_user
from datetime import datetime, timezone

router = APIRouter(prefix="/ai", tags=["AI Services"])


@router.get("/signals", response_model=List[AITradeSignalResponse])
async def get_trade_signals(symbol: str, timeframe: str = "1d", username: str = Depends(get_current_user)):
    ohlcv = await market_data_provider.get_historical_ohlcv(symbol, timeframe, limit=200)
    signal = await ai_model.predict(symbol, ohlcv)
    return [
        AITradeSignalResponse(
            id="sig_1", symbol=symbol, signal_type=signal.signal_type,
            confidence_score=signal.confidence, entry_price=signal.entry_price,
            target_price=signal.target_price, stop_loss=signal.stop_loss,
            timeframe=timeframe, strategy=signal.strategy,
            model_name=signal.model_name, xai_explanation=signal.xai_explanation,
            risk_score=signal.risk_score, created_at=datetime.now(timezone.utc),
        )
    ]


@router.post("/predict", response_model=AIPredictionResponse)
async def get_prediction(request: AIPredictionRequest, username: str = Depends(get_current_user)):
    ohlcv = await market_data_provider.get_historical_ohlcv(request.symbol, request.timeframe, limit=200)
    signal = await ai_model.predict(request.symbol, ohlcv)
    return AIPredictionResponse(
        symbol=request.symbol, timeframe=request.timeframe,
        predictions=[{"period": i + 1, "price": signal.entry_price * (1 + 0.01 * i)} for i in range(request.prediction_horizon)],
        confidence_intervals={"lower": signal.entry_price * 0.95 if signal.entry_price else 0, "upper": signal.entry_price * 1.05 if signal.entry_price else 0},
        feature_importance=signal.xai_explanation.get("feature_importance", {}),
        model_performance={"accuracy": 0.62, "precision": 0.58, "recall": 0.65, "f1_score": 0.61},
        timestamp=datetime.now(timezone.utc),
    )


@router.post("/sentiment", response_model=List[SentimentResponse])
async def get_sentiment(request: SentimentRequest, username: str = Depends(get_current_user)):
    results = []
    for symbol in request.symbols:
        result = await sentiment_analyzer.analyze_symbol_sentiment(symbol)
        results.append(SentimentResponse(**result, timestamp=datetime.now(timezone.utc)))
    return results


@router.post("/assistant/chat", response_model=AIAssistantResponse)
async def chat_with_assistant(request: AIAssistantRequest, username: str = Depends(get_current_user)):
    result = await assistant.process_message(
        message=request.message,
        context=request.context,
        conversation_id=request.conversation_id,
    )
    return AIAssistantResponse(**result)

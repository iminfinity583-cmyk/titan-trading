import numpy as np
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timezone
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class SignalResult:
    symbol: str
    signal_type: str
    confidence: float
    entry_price: Optional[float]
    target_price: Optional[float]
    stop_loss: Optional[float]
    strategy: str
    model_name: str
    features: List[str]
    xai_explanation: Dict[str, Any]
    risk_score: float


class TradingAIModel:
    def __init__(self):
        self.model_name = "TitanTransformer-v1"
        self._loaded = False

    async def load(self):
        logger.info(f"Loading AI model: {self.model_name}")
        self._loaded = True

    async def predict(self, symbol: str, ohlcv: List[Dict], additional_features: Optional[Dict] = None) -> SignalResult:
        if not self._loaded:
            await self.load()

        closes = np.array([c["close"] for c in ohlcv])
        volumes = np.array([c["volume"] for c in ohlcv])

        if len(closes) < 20:
            return SignalResult(
                symbol=symbol, signal_type="NEUTRAL", confidence=0.0,
                entry_price=None, target_price=None, stop_loss=None,
                strategy="insufficient_data", model_name=self.model_name,
                features=[], xai_explanation={}, risk_score=0.0,
            )

        returns = np.diff(closes) / closes[:-1]
        volatility = np.std(returns[-20:]) if len(returns) >= 20 else 0.01
        momentum = (closes[-1] / closes[-5] - 1) if len(closes) >= 5 else 0
        rsi_val = self._compute_rsi(closes, 14)
        volume_trend = volumes[-1] / np.mean(volumes[-5:]) if len(volumes) >= 5 else 1

        features = ["momentum", "volatility", "rsi", "volume_trend", "price_position"]
        price_position = (closes[-1] - min(closes[-20:])) / (max(closes[-20:]) - min(closes[-20:])) if len(closes) >= 20 and max(closes[-20:]) != min(closes[-20:]) else 0.5

        signal_score = (
            0.25 * np.tanh(momentum * 10) +
            0.20 * (0.5 - volatility * 10) +
            0.20 * (0.5 - (rsi_val / 100 - 0.5)) +
            0.15 * np.tanh(volume_trend - 1) +
            0.20 * (0.5 - price_position)
        )

        confidence = min(95, max(5, abs(signal_score) * 100))
        signal_type = "LONG" if signal_score > 0.15 else "SHORT" if signal_score < -0.15 else "NEUTRAL"

        current_price = float(closes[-1])
        entry = current_price
        target = current_price * (1 + signal_score * 0.5) if signal_type == "LONG" else current_price * (1 + abs(signal_score) * 0.5)
        stop = current_price * (1 - abs(signal_score) * 0.15) if signal_type == "LONG" else current_price * (1 + abs(signal_score) * 0.15)
        risk_score = min(10, max(1, volatility * 100))

        xai_explanation = {
            "feature_importance": {
                "momentum": round(0.25 * np.tanh(momentum * 10), 4),
                "volatility": round(0.20 * (0.5 - volatility * 10), 4),
                "rsi": round(0.20 * (0.5 - (rsi_val / 100 - 0.5)), 4),
                "volume_trend": round(0.15 * np.tanh(volume_trend - 1), 4),
                "price_position": round(0.20 * (0.5 - price_position), 4),
            },
            "decision_factors": {
                "momentum_signal": "bullish" if momentum > 0 else "bearish",
                "rsi_reading": f"{rsi_val:.1f} - {'overbought' if rsi_val > 70 else 'oversold' if rsi_val < 30 else 'neutral'}",
                "volatility_regime": "high" if volatility > 0.02 else "low" if volatility < 0.01 else "normal",
                "price_position_context": "near_high" if price_position > 0.7 else "near_low" if price_position < 0.3 else "mid_range",
            },
            "model_confidence_breakdown": {
                "direction_confidence": round(abs(signal_score) * 100, 2),
                "data_quality": "high" if len(ohlcv) > 100 else "medium" if len(ohlcv) > 50 else "low",
                "regime_confidence": "high" if volatility < 0.03 else "medium",
            },
        }

        return SignalResult(
            symbol=symbol, signal_type=signal_type, confidence=confidence,
            entry_price=entry, target_price=round(target, 2), stop_loss=round(stop, 2),
            strategy="ai_multi_factor", model_name=self.model_name,
            features=features, xai_explanation=xai_explanation, risk_score=risk_score,
        )

    def _compute_rsi(self, prices: np.ndarray, period: int = 14) -> float:
        if len(prices) < period + 1:
            return 50.0
        deltas = np.diff(prices)
        gains = deltas[deltas > 0].mean() if any(deltas > 0) else 0
        losses = -deltas[deltas < 0].mean() if any(deltas < 0) else 0.001
        rs = gains / losses if losses != 0 else 100
        return min(100, max(0, 100 - (100 / (1 + rs))))

    async def generate_trade_ideas(self, symbols: List[str], market_data: Dict[str, List[Dict]]) -> List[SignalResult]:
        signals = []
        for symbol in symbols:
            ohlcv = market_data.get(symbol, [])
            if ohlcv:
                signal = await self.predict(symbol, ohlcv)
                signals.append(signal)
        signals.sort(key=lambda s: s.confidence, reverse=True)
        return signals

    async def explain_prediction(self, symbol: str, signal: SignalResult) -> Dict[str, Any]:
        return {
            "model": signal.model_name,
            "symbol": symbol,
            "prediction": signal.signal_type,
            "confidence": signal.confidence,
            "feature_contributions": signal.xai_explanation.get("feature_importance", {}),
            "decision_process": signal.xai_explanation.get("decision_factors", {}),
            "model_uncertainty": signal.xai_explanation.get("model_confidence_breakdown", {}),
        }


ai_model = TradingAIModel()

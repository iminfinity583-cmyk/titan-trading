import numpy as np
from typing import List, Dict, Any, Optional
from collections import defaultdict


class SMCAnalyzer:
    def analyze(self, ohlcv: List[Dict[str, Any]]) -> Dict[str, Any]:
        if len(ohlcv) < 10:
            return {}

        closes = np.array([c["close"] for c in ohlcv])
        highs = np.array([c["high"] for c in ohlcv])
        lows = np.array([c["low"] for c in ohlcv])
        opens = np.array([c["open"] for c in ohlcv])

        return {
            "order_blocks": self._find_order_blocks(ohlcv, opens, closes, highs, lows),
            "fair_value_gaps": self._find_fvg(ohlcv, highs, lows),
            "market_structure": self._analyze_market_structure(highs, lows, closes),
            "liquidity_zones": self._find_liquidity_zones(highs, lows, closes),
            "premium_discount_zones": self._find_premium_discount_zones(ohlcv, highs, lows),
            "breaker_blocks": self._find_breaker_blocks(ohlcv, opens, closes, highs, lows),
            "mitigation_blocks": self._find_mitigation_blocks(ohlcv, opens, closes, highs, lows),
        }

    def _find_order_blocks(self, ohlcv: List[Dict], opens: np.ndarray, closes: np.ndarray, highs: np.ndarray, lows: np.ndarray) -> List[Dict]:
        blocks = []
        for i in range(2, len(ohlcv)):
            prev_gap = abs(closes[i-1] - opens[i-1]) > (highs[i-1] - lows[i-1]) * 0.6
            if prev_gap and closes[i] > opens[i] and closes[i-1] < opens[i-1]:
                blocks.append({
                    "type": "bullish",
                    "index": i,
                    "high": float(highs[i-1]),
                    "low": float(lows[i-1]),
                    "strength": "strong" if abs(closes[i-1] - opens[i-1]) > (highs[i-1] - lows[i-1]) * 0.7 else "moderate",
                })
            elif prev_gap and closes[i] < opens[i] and closes[i-1] > opens[i-1]:
                blocks.append({
                    "type": "bearish",
                    "index": i,
                    "high": float(highs[i-1]),
                    "low": float(lows[i-1]),
                    "strength": "strong" if abs(closes[i-1] - opens[i-1]) > (highs[i-1] - lows[i-1]) * 0.7 else "moderate",
                })
        return blocks

    def _find_fvg(self, ohlcv: List[Dict], highs: np.ndarray, lows: np.ndarray) -> List[Dict]:
        fvgs = []
        for i in range(1, len(ohlcv) - 1):
            if lows[i+1] > highs[i-1]:
                fvgs.append({
                    "type": "bullish",
                    "index": i,
                    "gap_high": float(lows[i+1]),
                    "gap_low": float(highs[i-1]),
                    "gap_size": float(lows[i+1] - highs[i-1]),
                    "status": "open",
                })
            elif highs[i+1] < lows[i-1]:
                fvgs.append({
                    "type": "bearish",
                    "index": i,
                    "gap_high": float(highs[i-1]),
                    "gap_low": float(lows[i+1]),
                    "gap_size": float(highs[i-1] - lows[i+1]),
                    "status": "open",
                })
        return fvgs

    def _analyze_market_structure(self, highs: np.ndarray, lows: np.ndarray, closes: np.ndarray) -> Dict[str, Any]:
        higher_highs = sum(1 for i in range(1, len(highs)) if highs[i] > highs[i-1])
        higher_lows = sum(1 for i in range(1, len(lows)) if lows[i] > lows[i-1])
        trend_strength = (higher_highs + higher_lows) / (len(highs) * 2) * 100 if len(highs) > 0 else 0

        structure = "uptrend" if closes[-5:].mean() > closes[:5].mean() else "downtrend" if closes[-5:].mean() < closes[:5].mean() else "ranging"

        swings_high = []
        swings_low = []
        for i in range(1, len(highs) - 1):
            if highs[i] > highs[i-1] and highs[i] > highs[i+1]:
                swings_high.append({"index": i, "price": float(highs[i])})
            if lows[i] < lows[i-1] and lows[i] < lows[i+1]:
                swings_low.append({"index": i, "price": float(lows[i])})

        return {
            "structure": structure,
            "trend_strength": round(trend_strength, 2),
            "swings_high": swings_high,
            "swings_low": swings_low,
            "last_break": self._detect_structure_break(highs, lows, closes),
        }

    def _detect_structure_break(self, highs: np.ndarray, lows: np.ndarray, closes: np.ndarray) -> Optional[Dict]:
        if len(closes) < 5:
            return None
        recent = closes[-5:]
        if recent[-1] > max(recent[:-1]):
            return {"direction": "bullish", "level": float(max(recent[:-1]))}
        elif recent[-1] < min(recent[:-1]):
            return {"direction": "bearish", "level": float(min(recent[:-1]))}
        return None

    def _find_liquidity_zones(self, highs: np.ndarray, lows: np.ndarray, closes: np.ndarray) -> List[Dict]:
        zones = []
        recent_window = min(20, len(highs) // 2)
        if len(highs) > recent_window:
            zones.append({"type": "resistance", "price": float(max(highs[-recent_window:])), "strength": "strong"})
            zones.append({"type": "support", "price": float(min(lows[-recent_window:])), "strength": "strong"})

        for i in range(2, len(highs) - 2):
            if highs[i] == max(highs[i-2:i+3]):
                zones.append({"type": "swing_high", "price": float(highs[i]), "strength": "moderate"})
            if lows[i] == min(lows[i-2:i+3]):
                zones.append({"type": "swing_low", "price": float(lows[i]), "strength": "moderate"})
        return zones

    def _find_premium_discount_zones(self, ohlcv: List[Dict], highs: np.ndarray, lows: np.ndarray) -> List[Dict]:
        if len(ohlcv) < 5:
            return []
        range_high = max(highs[-20:]) if len(highs) >= 20 else max(highs)
        range_low = min(lows[-20:]) if len(lows) >= 20 else min(lows)
        midpoint = (range_high + range_low) / 2
        return [
            {"zone": "premium", "high": float(range_high), "low": float(midpoint), "description": "Fair value gap sell zone"},
            {"zone": "discount", "high": float(midpoint), "low": float(range_low), "description": "Fair value gap buy zone"},
        ]

    def _find_breaker_blocks(self, ohlcv: List[Dict], opens: np.ndarray, closes: np.ndarray, highs: np.ndarray, lows: np.ndarray) -> List[Dict]:
        blocks = []
        for i in range(2, len(ohlcv)):
            if closes[i-1] > opens[i-1] and closes[i] < opens[i] and closes[i] < lows[i-1]:
                blocks.append({
                    "type": "bearish_breaker",
                    "index": i,
                    "high": float(highs[i-1]),
                    "low": float(lows[i-1]),
                })
            elif closes[i-1] < opens[i-1] and closes[i] > opens[i] and closes[i] > highs[i-1]:
                blocks.append({
                    "type": "bullish_breaker",
                    "index": i,
                    "high": float(highs[i-1]),
                    "low": float(lows[i-1]),
                })
        return blocks

    def _find_mitigation_blocks(self, ohlcv: List[Dict], opens: np.ndarray, closes: np.ndarray, highs: np.ndarray, lows: np.ndarray) -> List[Dict]:
        blocks = []
        for i in range(3, len(ohlcv)):
            if closes[i-1] > opens[i-1] and closes[i-2] < opens[i-2]:
                if lows[i] <= highs[i-1] and lows[i] >= lows[i-1]:
                    blocks.append({
                        "type": "bullish_mitigation",
                        "index": i,
                        "mitigated_level": float(highs[i-1]),
                        "current_price": float(closes[i]),
                    })
            elif closes[i-1] < opens[i-1] and closes[i-2] > opens[i-2]:
                if highs[i] >= lows[i-1] and highs[i] <= highs[i-1]:
                    blocks.append({
                        "type": "bearish_mitigation",
                        "index": i,
                        "mitigated_level": float(lows[i-1]),
                        "current_price": float(closes[i]),
                    })
        return blocks


smc_analyzer = SMCAnalyzer()

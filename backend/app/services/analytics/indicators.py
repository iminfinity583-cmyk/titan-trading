import numpy as np
from typing import List, Dict, Any, Optional
from collections import defaultdict


class TechnicalIndicators:
    @staticmethod
    def sma(data: np.ndarray, period: int) -> np.ndarray:
        if len(data) < period:
            return np.array([])
        result = np.convolve(data, np.ones(period), "valid") / period
        return np.concatenate([np.full(period - 1, np.nan), result])

    @staticmethod
    def ema(data: np.ndarray, period: int) -> np.ndarray:
        if len(data) < period:
            return np.array([])
        multiplier = 2 / (period + 1)
        result = np.full(len(data), np.nan)
        result[period - 1] = np.mean(data[:period])
        for i in range(period, len(data)):
            result[i] = (data[i] - result[i - 1]) * multiplier + result[i - 1]
        return result

    @staticmethod
    def rsi(data: np.ndarray, period: int = 14) -> np.ndarray:
        if len(data) < period + 1:
            return np.array([])
        deltas = np.diff(data)
        gains = np.where(deltas > 0, deltas, 0)
        losses = np.where(deltas < 0, -deltas, 0)
        avg_gain = TechnicalIndicators.sma(gains, period)
        avg_loss = TechnicalIndicators.sma(losses, period)
        rs = np.where(avg_loss != 0, avg_gain / avg_loss, 100)
        result = 100 - (100 / (1 + rs))
        return np.concatenate([np.full(period, np.nan), result])

    @staticmethod
    def macd(data: np.ndarray, fast: int = 12, slow: int = 26, signal: int = 9) -> Dict[str, np.ndarray]:
        ema_fast = TechnicalIndicators.ema(data, fast)
        ema_slow = TechnicalIndicators.ema(data, slow)
        macd_line = ema_fast - ema_slow
        signal_line = TechnicalIndicators.ema(macd_line, signal)
        histogram = macd_line - signal_line
        return {"macd": macd_line, "signal": signal_line, "histogram": histogram}

    @staticmethod
    def bollinger_bands(data: np.ndarray, period: int = 20, std_dev: float = 2) -> Dict[str, np.ndarray]:
        middle = TechnicalIndicators.sma(data, period)
        std = np.full(len(data), np.nan)
        for i in range(period - 1, len(data)):
            std[i] = np.std(data[i - period + 1:i + 1])
        upper = middle + std_dev * std
        lower = middle - std_dev * std
        return {"upper": upper, "middle": middle, "lower": lower}

    @staticmethod
    def atr(high: np.ndarray, low: np.ndarray, close: np.ndarray, period: int = 14) -> np.ndarray:
        if len(close) < period + 1:
            return np.array([])
        tr = np.maximum(high[1:] - low[1:],
                        np.maximum(abs(high[1:] - close[:-1]), abs(low[1:] - close[:-1])))
        return TechnicalIndicators.sma(np.concatenate([[high[0] - low[0]], tr]), period)

    @staticmethod
    def stochastic(high: np.ndarray, low: np.ndarray, close: np.ndarray, k_period: int = 14, d_period: int = 3) -> Dict[str, np.ndarray]:
        if len(close) < k_period + d_period:
            return {"k": np.array([]), "d": np.array([])}
        k = np.full(len(close), np.nan)
        for i in range(k_period - 1, len(close)):
            hh = max(high[i - k_period + 1:i + 1])
            ll = min(low[i - k_period + 1:i + 1])
            k[i] = (close[i] - ll) / (hh - ll) * 100 if hh != ll else 50
        d = TechnicalIndicators.sma(k, d_period)
        return {"k": k, "d": d}

    @staticmethod
    def vwap(high: np.ndarray, low: np.ndarray, close: np.ndarray, volume: np.ndarray) -> np.ndarray:
        typical_price = (high + low + close) / 3
        cumulative_pv = np.cumsum(typical_price * volume)
        cumulative_v = np.cumsum(volume)
        return cumulative_pv / np.where(cumulative_v == 0, 1, cumulative_v)

    @staticmethod
    def ichimoku(high: np.ndarray, low: np.ndarray, close: np.ndarray) -> Dict[str, np.ndarray]:
        tenkan = (high[:9].max() + low[:9].min()) / 2 if len(high) >= 9 else np.nan
        kijun = (high[:26].max() + low[:26].min()) / 2 if len(high) >= 26 else np.nan
        return {"tenkan_sen": np.full(len(close), tenkan), "kijun_sen": np.full(len(close), kijun)}

    def compute_all(self, ohlcv: List[Dict[str, Any]], indicators: List[str], params: Optional[Dict] = None) -> Dict[str, Any]:
        if not ohlcv:
            return {}
        params = params or {}

        closes = np.array([c["close"] for c in ohlcv])
        highs = np.array([c["high"] for c in ohlcv])
        lows = np.array([c["low"] for c in ohlcv])
        opens = np.array([c["open"] for c in ohlcv])
        volumes = np.array([c["volume"] for c in ohlcv])

        result = {}
        for ind in indicators:
            ind_upper = ind.upper()
            if ind_upper == "SMA":
                period = params.get("sma_period", 20)
                result["sma"] = self.sma(closes, period).tolist()
            elif ind_upper == "EMA":
                period = params.get("ema_period", 20)
                result["ema"] = self.ema(closes, period).tolist()
            elif ind_upper == "RSI":
                period = params.get("rsi_period", 14)
                result["rsi"] = self.rsi(closes, period).tolist()
            elif ind_upper == "MACD":
                macd_result = self.macd(
                    closes,
                    params.get("macd_fast", 12),
                    params.get("macd_slow", 26),
                    params.get("macd_signal", 9),
                )
                result["macd"] = {k: v.tolist() for k, v in macd_result.items()}
            elif ind_upper == "BB":
                period = params.get("bb_period", 20)
                bb_result = self.bollinger_bands(closes, period, params.get("bb_std", 2))
                result["bollinger_bands"] = {k: v.tolist() for k, v in bb_result.items()}
            elif ind_upper == "ATR":
                period = params.get("atr_period", 14)
                result["atr"] = self.atr(highs, lows, closes, period).tolist()
            elif ind_upper == "STOCH":
                stoch_result = self.stochastic(
                    highs, lows, closes,
                    params.get("stoch_k", 14),
                    params.get("stoch_d", 3),
                )
                result["stochastic"] = {k: v.tolist() for k, v in stoch_result.items()}
            elif ind_upper == "VWAP":
                result["vwap"] = self.vwap(highs, lows, closes, volumes).tolist()
            elif ind_upper == "ICHIMOKU":
                result["ichimoku"] = self.ichimoku(highs, lows, closes)
        return result


indicators = TechnicalIndicators()

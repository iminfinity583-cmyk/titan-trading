import numpy as np
from typing import List, Dict, Any


class OrderFlowAnalyzer:
    def analyze(self, ohlcv: List[Dict[str, Any]], bids_volume: List[float] = None, asks_volume: List[float] = None) -> Dict[str, Any]:
        if len(ohlcv) < 2:
            return {}

        if bids_volume is None:
            bids_volume = [np.random.exponential(v) for v in [v["volume"] for v in ohlcv]]
        if asks_volume is None:
            asks_volume = [np.random.exponential(v) for v in [v["volume"] for v in ohlcv]]

        delta = [b - a for b, a in zip(bids_volume, asks_volume)]
        cumulative_delta = list(np.cumsum(delta))

        closures = [c["close"] for c in ohlcv]
        footprints = []
        for i in range(min(10, len(ohlcv))):
            footprints.append({
                "index": i,
                "close": closures[i],
                "bid_volume": int(bids_volume[i]),
                "ask_volume": int(asks_volume[i]),
                "delta": delta[i],
                "cumulative_delta": cumulative_delta[i],
            })

        return {
            "bids_volume": int(sum(bids_volume)),
            "asks_volume": int(sum(asks_volume)),
            "delta": int(sum(delta)),
            "cumulative_delta": int(cumulative_delta[-1]) if cumulative_delta else 0,
            "imbalances": self._find_imbalances(bids_volume, asks_volume),
            "footprints": footprints,
        }

    def _find_imbalances(self, bids: List[float], asks: List[float]) -> List[Dict]:
        imbalances = []
        for i, (b, a) in enumerate(zip(bids, asks)):
            if a > 0 and b / a > 2:
                imbalances.append({"index": i, "type": "bullish", "ratio": round(b / a, 2)})
            elif b > 0 and a / b > 2:
                imbalances.append({"index": i, "type": "bearish", "ratio": round(a / b, 2)})
        return imbalances


order_flow_analyzer = OrderFlowAnalyzer()

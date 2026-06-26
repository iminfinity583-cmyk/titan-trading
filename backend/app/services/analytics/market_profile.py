import numpy as np
from typing import List, Dict, Any
from collections import defaultdict


class MarketProfileAnalyzer:
    def analyze(self, ohlcv: List[Dict[str, Any]], timeframe: str = "1d") -> Dict[str, Any]:
        if len(ohlcv) < 2:
            return {}

        highs = np.array([c["high"] for c in ohlcv])
        lows = np.array([c["low"] for c in ohlcv])
        closes = np.array([c["close"] for c in ohlcv])

        initial_balance_high = max(highs[:3]) if len(highs) >= 3 else max(highs)
        initial_balance_low = min(lows[:3]) if len(lows) >= 3 else min(lows)

        total_range_high = max(highs)
        total_range_low = min(lows)
        midpoint = (total_range_high + total_range_low) / 2

        value_area_pct = 70
        price_buckets = 20
        bucket_size = (total_range_high - total_range_low) / price_buckets if total_range_high != total_range_low else 1

        tpo_counts = defaultdict(int)
        for i, bar in enumerate(ohlcv):
            letter = chr(65 + min(i, 25))
            for bucket in range(price_buckets):
                bucket_low = total_range_low + bucket * bucket_size
                bucket_high = bucket_low + bucket_size
                if bar["high"] > bucket_low and bar["low"] < bucket_high:
                    tpo_counts[bucket] += 1

        sorted_tpos = sorted(tpo_counts.items(), key=lambda x: x[1], reverse=True)
        total_tpos = sum(c for _, c in tpo_counts)
        target_volume = total_tpos * value_area_pct / 100

        poc_bucket = sorted_tpos[0][0] if sorted_tpos else 0
        poc_price = total_range_low + (poc_bucket + 0.5) * bucket_size

        value_area_buckets = {poc_bucket}
        cumulative = tpo_counts[poc_bucket]
        above = poc_bucket + 1
        below = poc_bucket - 1
        while cumulative < target_volume and (above < price_buckets or below >= 0):
            if above < price_buckets and (below < 0 or tpo_counts.get(above, 0) >= tpo_counts.get(below, 0)):
                if above not in value_area_buckets:
                    cumulative += tpo_counts.get(above, 0)
                    value_area_buckets.add(above)
                above += 1
            elif below >= 0:
                if below not in value_area_buckets:
                    cumulative += tpo_counts.get(below, 0)
                    value_area_buckets.add(below)
                below -= 1

        va_high = total_range_low + (max(value_area_buckets) + 1) * bucket_size
        va_low = total_range_low + min(value_area_buckets) * bucket_size

        if closes[-1] > va_high:
            market_type = "Trending Up"
        elif closes[-1] < va_low:
            market_type = "Trending Down"
        elif total_range_high - total_range_low > 3 * (va_high - va_low):
            market_type = "Volatile"
        else:
            market_type = "Trading Range"

        letter_pattern = "".join(chr(65 + min(i, 25)) for i in range(len(ohlcv)))

        return {
            "initial_balance": (round(initial_balance_high, 2), round(initial_balance_low, 2)),
            "value_area": (round(va_high, 2), round(va_low, 2)),
            "poc": round(poc_price, 2),
            "market_type": market_type,
            "tpo_count": total_tpos,
            "letter_pattern": letter_pattern,
            "total_range": (round(total_range_high, 2), round(total_range_low, 2)),
        }


market_profile_analyzer = MarketProfileAnalyzer()

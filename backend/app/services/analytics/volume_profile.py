import numpy as np
from typing import List, Dict, Any
from collections import defaultdict


class VolumeProfileAnalyzer:
    PRICE_BUCKETS = 50

    def analyze(self, ohlcv: List[Dict[str, Any]], value_area_pct: float = 70) -> Dict[str, Any]:
        if len(ohlcv) < 2:
            return {}

        prices = np.array([(c["high"] + c["low"]) / 2 for c in ohlcv])
        volumes = np.array([c["volume"] for c in ohlcv])
        highs = np.array([c["high"] for c in ohlcv])
        lows = np.array([c["low"] for c in ohlcv])

        price_min = min(lows)
        price_max = max(highs)
        bucket_size = (price_max - price_min) / self.PRICE_BUCKETS

        volume_by_price = defaultdict(float)
        for i in range(len(ohlcv)):
            for bucket in range(self.PRICE_BUCKETS):
                bucket_low = price_min + bucket * bucket_size
                bucket_high = bucket_low + bucket_size
                overlap = max(0, min(highs[i], bucket_high) - max(lows[i], bucket_low))
                if overlap > 0:
                    volume_by_price[bucket] += volumes[i] * (overlap / (highs[i] - lows[i])) if highs[i] != lows[i] else volumes[i] / self.PRICE_BUCKETS

        sorted_buckets = sorted(volume_by_price.items(), key=lambda x: x[1], reverse=True)
        total_volume = sum(v for _, v in volume_by_price.items())
        target_volume = total_volume * value_area_pct / 100

        poc_bucket, poc_volume = sorted_buckets[0]
        poc_price = price_min + (poc_bucket + 0.5) * bucket_size

        cumulative = 0
        value_area_buckets = set()
        value_area_buckets.add(poc_bucket)
        cumulative += poc_volume

        above = poc_bucket + 1
        below = poc_bucket - 1
        while cumulative < target_volume and (above < self.PRICE_BUCKETS or below >= 0):
            if above < self.PRICE_BUCKETS and (below < 0 or volume_by_price.get(above, 0) >= volume_by_price.get(below, 0)):
                if above not in value_area_buckets:
                    cumulative += volume_by_price.get(above, 0)
                    value_area_buckets.add(above)
                above += 1
            elif below >= 0:
                if below not in value_area_buckets:
                    cumulative += volume_by_price.get(below, 0)
                    value_area_buckets.add(below)
                below -= 1

        va_high = price_min + (max(value_area_buckets) + 1) * bucket_size
        va_low = price_min + min(value_area_buckets) * bucket_size

        distribution = [
            {
                "price_level": round(price_min + (b + 0.5) * bucket_size, 2),
                "volume": int(v),
                "is_value_area": b in value_area_buckets,
                "is_poc": b == poc_bucket,
            }
            for b, v in sorted(volume_by_price.items())
        ]

        return {
            "value_area_high": round(va_high, 2),
            "value_area_low": round(va_low, 2),
            "poc_price": round(poc_price, 2),
            "volume_distribution": distribution,
            "total_volume": int(total_volume),
            "value_area_volume": int(cumulative),
            "value_area_pct": round(cumulative / total_volume * 100, 2) if total_volume > 0 else 0,
        }


volume_profile_analyzer = VolumeProfileAnalyzer()

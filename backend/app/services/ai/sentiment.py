import numpy as np
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timezone

logger = logging.getLogger(__name__)


class SentimentAnalyzer:
    def __init__(self):
        self._positive_words = {"beat", "surge", "growth", "profit", "upgrade", "bullish", "positive", "strong", "record", "exceed", "outperform", "innovation", "expansion", "dividend", "buyback"}
        self._negative_words = {"miss", "decline", "loss", "downgrade", "bearish", "negative", "weak", "investigation", "lawsuit", "recall", "debt", "default", "layoff", "restructuring", "volatile"}

    async def analyze_news(self, news_items: List[Dict[str, Any]]) -> Dict[str, Any]:
        if not news_items:
            return {"overall_score": 0, "items_analyzed": 0, "sources": {}}

        scores = []
        source_scores = {}

        for item in news_items:
            headline = item.get("headline", "")
            summary = item.get("summary", "")
            text = f"{headline} {summary}".lower()
            source = item.get("source", "unknown")

            words = set(text.split())
            positive_count = len(words & self._positive_words)
            negative_count = len(words & self._negative_words)
            total = positive_count + negative_count

            score = 0
            if total > 0:
                score = (positive_count - negative_count) / total
            scores.append(score)

            if source not in source_scores:
                source_scores[source] = []
            source_scores[source].append(score)

        overall = np.mean(scores) if scores else 0
        source_avg = {s: round(np.mean(ss), 3) for s, ss in source_scores.items()}

        return {
            "overall_score": round(overall, 3),
            "items_analyzed": len(news_items),
            "sentiment_distribution": {
                "positive": sum(1 for s in scores if s > 0.1),
                "neutral": sum(1 for s in scores if -0.1 <= s <= 0.1),
                "negative": sum(1 for s in scores if s < -0.1),
            },
            "sources": source_avg,
        }

    async def analyze_symbol_sentiment(self, symbol: str) -> Dict[str, Any]:
        mock_score = np.random.randn() * 0.3
        return {
            "symbol": symbol,
            "overall_score": round(max(-1, min(1, mock_score)), 3),
            "news_sentiment": round(max(-1, min(1, mock_score + np.random.randn() * 0.1)), 3),
            "social_media_sentiment": round(max(-1, min(1, mock_score + np.random.randn() * 0.15)), 3),
            "earnings_sentiment": round(max(-1, min(1, mock_score + np.random.randn() * 0.2)), 3),
            "mentions_count": int(np.random.exponential(500)),
            "trending": bool(np.random.random() > 0.8),
            "sources": {"news": 10, "twitter": 50, "reddit": 30, "stocktwits": 15},
        }


sentiment_analyzer = SentimentAnalyzer()

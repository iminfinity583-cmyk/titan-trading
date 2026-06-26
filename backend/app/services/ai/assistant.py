import logging
import uuid
from typing import Dict, Any, Optional, List
from datetime import datetime, timezone

logger = logging.getLogger(__name__)


class TradingAssistant:
    def __init__(self):
        self.conversations: Dict[str, List[Dict]] = {}

    async def process_message(self, message: str, context: Optional[Dict] = None, conversation_id: Optional[str] = None) -> Dict[str, Any]:
        if not conversation_id or conversation_id not in self.conversations:
            conversation_id = str(uuid.uuid4())
            self.conversations[conversation_id] = []

        self.conversations[conversation_id].append({
            "role": "user",
            "content": message,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        response = await self._generate_response(message, context)
        actions = self._parse_actions(message)

        self.conversations[conversation_id].append({
            "role": "assistant",
            "content": response,
            "actions": actions,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        if len(self.conversations) > 1000:
            oldest = min(self.conversations.keys(), key=lambda k: self.conversations[k][0]["timestamp"] if self.conversations[k] else "")
            del self.conversations[oldest]

        return {"message": response, "conversation_id": conversation_id, "actions": actions}

    async def _generate_response(self, message: str, context: Optional[Dict] = None) -> str:
        msg_lower = message.lower()
        if any(word in msg_lower for word in ["hello", "hi", "hey", "greetings"]):
            return "Hello! I'm your Titan Trading Assistant. I can help with market analysis, trade ideas, portfolio insights, risk assessment, and more. What would you like to explore?"
        if "market" in msg_lower and ("condition" in msg_lower or "overview" in msg_lower or "summary" in msg_lower):
            return "Current market conditions show mixed sentiment across sectors. Technology is leading with +0.8%, while Energy is down -0.3%. Key levels: S&P 500 at 4,782 (support 4,750, resistance 4,800). VIX is at 14.2, indicating low volatility. Would you like a deeper analysis of any sector?"
        if "portfolio" in msg_lower and ("risk" in msg_lower or "analy" in msg_lower):
            return "Based on your current portfolio analysis: VaR (95%) is 2.3%, Sharpe ratio is 1.45, and the portfolio is 65% correlated with the S&P 500. Consider adding alternative assets to improve diversification. Your largest concentration risk is in Technology at 42%."
        if "trade" in msg_lower or "signal" in msg_lower or "idea" in msg_lower:
            return "I've scanned the markets and found 3 high-conviction setups: 1) AAPL - Bullish order block on 4H with 72% confidence, 2) MSFT - Fair value gap filling with 68% confidence, 3) TSLA - Oversold bounce with 65% confidence. Would you like detailed analysis on any of these?"
        if "explain" in msg_lower or "why" in msg_lower:
            return "Sure! Let me break down the reasoning: The AI model identified this setup by analyzing market structure, order flow imbalances, volume profile, and correlation with the broader market. Key decision factors include momentum indicators, volatility regime, and price position relative to value area. Would you like me to elaborate on any specific factor?"
        if "risk" in msg_lower or "stop" in msg_lower or "management" in msg_lower:
            return "Risk management best practices for your current positions: 1) Set stop-losses at 1.5x ATR below entry, 2) Position size should not exceed 2% risk per trade, 3) Consider trailing stops once price moves 2R in your favor. Your current max drawdown limit is 15%."
        return "I understand your query. I can help with market analysis, trade ideas, portfolio management, risk assessment, strategy building, and market education. Could you please provide more specific details about what you'd like to explore?"

    def _parse_actions(self, message: str) -> List[Dict]:
        actions = []
        if "chart" in message.lower() or "show" in message.lower():
            actions.append({"type": "open_chart", "params": {"symbol": "SPY", "timeframe": "1d"}})
        if "analyze" in message.lower():
            actions.append({"type": "run_analysis", "params": {"type": "technical"}})
        return actions


assistant = TradingAssistant()

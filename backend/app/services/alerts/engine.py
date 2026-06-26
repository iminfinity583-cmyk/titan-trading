import asyncio
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime, timezone
from app.db.redis_cache import redis_client

logger = logging.getLogger(__name__)


class AlertEngine:
    def __init__(self):
        self._running = False

    async def evaluate_alert(self, alert: Dict, market_data: Dict) -> Dict[str, Any]:
        symbol = alert.get("symbol")
        condition = alert.get("condition")
        value = alert.get("value")
        secondary = alert.get("secondary_value")
        current_price = market_data.get("close", 0)

        triggered = False
        match condition:
            case "above":
                triggered = current_price > value
            case "below":
                triggered = current_price < value
            case "crosses_above":
                triggered = current_price > value
            case "crosses_below":
                triggered = current_price < value
            case "between":
                triggered = value <= current_price <= (secondary or value)
            case "outside":
                triggered = current_price < value or current_price > (secondary or value)

        if triggered and alert.get("is_active"):
            await self.fire_alert(alert, current_price)
            return {"triggered": True, "current_price": current_price}

        return {"triggered": False, "current_price": current_price}

    async def fire_alert(self, alert: Dict, current_price: float):
        alert_id = alert.get("id", "unknown")
        logger.info(f"Alert {alert_id} fired for {alert.get('symbol')} at {current_price}")
        await redis_client.publish("alerts", {
            "alert_id": alert_id,
            "symbol": alert.get("symbol"),
            "message": alert.get("message", f"Price alert triggered at {current_price}"),
            "current_price": current_price,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

    async def check_alerts(self, alerts: List[Dict], market_data: Dict[str, Dict]) -> List[Dict]:
        results = []
        for alert in alerts:
            data = market_data.get(alert.get("symbol", ""), {})
            if data:
                result = await self.evaluate_alert(alert, data)
                if result["triggered"]:
                    results.append({"alert": alert, "result": result})
        return results


alert_engine = AlertEngine()

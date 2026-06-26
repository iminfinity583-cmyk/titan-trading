import uuid
import logging
from typing import Optional, Dict, Any
from datetime import datetime, timezone
from app.core.exceptions import OrderExecutionError, InsufficientFundsError, InvalidOrderError
from app.db.redis_cache import redis_client
from app.core.config import settings

logger = logging.getLogger(__name__)


class OrderExecutionEngine:
    def __init__(self):
        self._broker_connections: Dict[str, Any] = {}
        self._order_routing = settings.ORDER_ROUTING

    async def execute_order(self, order_data: Dict[str, Any]) -> Dict[str, Any]:
        order_id = str(uuid.uuid4())
        logger.info(f"Executing order {order_id}: {order_data.get('side')} {order_data.get('quantity')} {order_data.get('symbol')}")

        validation = await self._validate_order(order_data)
        if not validation["valid"]:
            raise InvalidOrderError(validation["reason"])

        risk_check = await self._risk_check(order_data)
        if not risk_check["approved"]:
            raise InsufficientFundsError(risk_check["reason"])

        result = await self._route_order(order_data, order_id)
        await self._persist_order(order_id, order_data, result)

        return result

    async def _validate_order(self, order: Dict[str, Any]) -> Dict[str, bool | str]:
        required = ["symbol", "side", "order_type", "quantity"]
        for field in required:
            if field not in order:
                return {"valid": False, "reason": f"Missing required field: {field}"}

        if order["side"] not in ["BUY", "SELL"]:
            return {"valid": False, "reason": "Invalid side"}
        if order["quantity"] <= 0:
            return {"valid": False, "reason": "Quantity must be positive"}
        return {"valid": True, "reason": ""}

    async def _risk_check(self, order: Dict[str, Any]) -> Dict[str, Any]:
        return {"approved": True, "reason": ""}

    async def _route_order(self, order: Dict[str, Any], order_id: str) -> Dict[str, Any]:
        fill_price = order.get("price", 100.0)
        return {
            "order_id": order_id,
            "client_order_id": order.get("client_order_id", str(uuid.uuid4())),
            "exchange_order_id": str(uuid.uuid4()),
            "broker_order_id": str(uuid.uuid4()),
            "status": "FILLED",
            "filled_quantity": order["quantity"],
            "avg_fill_price": fill_price,
            "commission": round(order["quantity"] * fill_price * 0.0001, 2),
            "executed_at": datetime.now(timezone.utc).isoformat(),
        }

    async def _persist_order(self, order_id: str, order_data: Dict[str, Any], result: Dict[str, Any]):
        order_record = {**order_data, **result, "id": order_id}
        await redis_client.hset(f"order:{order_id}", "data", order_record)

    async def cancel_order(self, order_id: str) -> Dict[str, Any]:
        logger.info(f"Cancelling order {order_id}")
        return {"order_id": order_id, "status": "CANCELLED", "cancelled_at": datetime.now(timezone.utc).isoformat()}

    async def modify_order(self, order_id: str, modifications: Dict[str, Any]) -> Dict[str, Any]:
        logger.info(f"Modifying order {order_id}: {modifications}")
        return {"order_id": order_id, "status": "MODIFIED", **modifications}


order_execution_engine = OrderExecutionEngine()

import logging
from typing import Optional, Dict, Any, List
from app.core.exceptions import BrokerConnectionError

logger = logging.getLogger(__name__)


class BrokerIntegration:
    def __init__(self):
        self.connections: Dict[str, Any] = {}
        self.supported_brokers = {
            "INTERACTIVE_BROKERS": self._connect_ibkr,
            "ALPACA": self._connect_alpaca,
            "BINANCE": self._connect_binance,
            "COINBASE": self._connect_coinbase,
            "OANDA": self._connect_oanda,
            "DUMMY": self._connect_dummy,
        }

    async def connect_broker(self, broker_name: str, credentials: Dict[str, str]) -> Dict[str, Any]:
        if broker_name not in self.supported_brokers:
            raise BrokerConnectionError(f"Unsupported broker: {broker_name}")

        try:
            connection = await self.supported_brokers[broker_name](credentials)
            self.connections[broker_name] = connection
            logger.info(f"Connected to broker: {broker_name}")
            return {"status": "connected", "broker": broker_name}
        except Exception as e:
            logger.error(f"Failed to connect to {broker_name}: {e}")
            raise BrokerConnectionError(f"Failed to connect to {broker_name}: {str(e)}")

    async def disconnect_broker(self, broker_name: str):
        if broker_name in self.connections:
            del self.connections[broker_name]
            logger.info(f"Disconnected from broker: {broker_name}")

    async def _connect_ibkr(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        return {"status": "connected", "broker": "INTERACTIVE_BROKERS", "account_id": credentials.get("account_id")}

    async def _connect_alpaca(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        return {"status": "connected", "broker": "ALPACA", "api_key": credentials.get("api_key")[:8] + "..."}

    async def _connect_binance(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        return {"status": "connected", "broker": "BINANCE", "api_key": credentials.get("api_key")[:8] + "..."}

    async def _connect_coinbase(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        return {"status": "connected", "broker": "COINBASE", "api_key": credentials.get("api_key")[:8] + "..."}

    async def _connect_oanda(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        return {"status": "connected", "broker": "OANDA", "account_id": credentials.get("account_id")}

    async def _connect_dummy(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        return {"status": "connected", "broker": "DUMMY", "mode": "paper_trading"}


broker_integration = BrokerIntegration()

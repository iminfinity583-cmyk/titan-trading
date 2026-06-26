from typing import Any, Optional


class TitanTradingError(Exception):
    def __init__(self, message: str, code: str = "INTERNAL_ERROR", status_code: int = 500, details: Optional[Any] = None):
        self.message = message
        self.code = code
        self.status_code = status_code
        self.details = details
        super().__init__(self.message)


class MarketDataError(TitanTradingError):
    def __init__(self, message: str, details: Optional[Any] = None):
        super().__init__(message, code="MARKET_DATA_ERROR", status_code=502, details=details)


class OrderExecutionError(TitanTradingError):
    def __init__(self, message: str, details: Optional[Any] = None):
        super().__init__(message, code="ORDER_EXECUTION_ERROR", status_code=502, details=details)


class InsufficientFundsError(TitanTradingError):
    def __init__(self, message: str = "Insufficient funds", details: Optional[Any] = None):
        super().__init__(message, code="INSUFFICIENT_FUNDS", status_code=400, details=details)


class PositionLimitError(TitanTradingError):
    def __init__(self, message: str = "Position limit exceeded", details: Optional[Any] = None):
        super().__init__(message, code="POSITION_LIMIT_ERROR", status_code=400, details=details)


class InvalidOrderError(TitanTradingError):
    def __init__(self, message: str = "Invalid order", details: Optional[Any] = None):
        super().__init__(message, code="INVALID_ORDER", status_code=400, details=details)


class AuthenticationError(TitanTradingError):
    def __init__(self, message: str = "Authentication failed", details: Optional[Any] = None):
        super().__init__(message, code="AUTHENTICATION_ERROR", status_code=401, details=details)


class AuthorizationError(TitanTradingError):
    def __init__(self, message: str = "Not authorized", details: Optional[Any] = None):
        super().__init__(message, code="AUTHORIZATION_ERROR", status_code=403, details=details)


class RateLimitError(TitanTradingError):
    def __init__(self, message: str = "Rate limit exceeded", details: Optional[Any] = None):
        super().__init__(message, code="RATE_LIMIT_ERROR", status_code=429, details=details)


class BrokerConnectionError(TitanTradingError):
    def __init__(self, message: str = "Broker connection failed", details: Optional[Any] = None):
        super().__init__(message, code="BROKER_CONNECTION_ERROR", status_code=502, details=details)


class ValidationError(TitanTradingError):
    def __init__(self, message: str = "Validation error", details: Optional[Any] = None):
        super().__init__(message, code="VALIDATION_ERROR", status_code=422, details=details)

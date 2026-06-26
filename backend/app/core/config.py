from pydantic_settings import BaseSettings
from typing import Optional, List
import os


class Settings(BaseSettings):
    PROJECT_NAME: str = "Titan Trading Platform"
    VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api/v1"
    DEBUG: bool = False

    POSTGRES_USER: str = "titan"
    POSTGRES_PASSWORD: str = "titan_secret"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "titan_trading"
    DATABASE_URL: Optional[str] = None

    @property
    def db_url(self) -> str:
        if self.DATABASE_URL:
            return self.DATABASE_URL
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_PASSWORD: Optional[str] = None
    REDIS_DB: int = 0

    @property
    def redis_url(self) -> str:
        if self.REDIS_PASSWORD:
            return f"redis://:{self.REDIS_PASSWORD}@{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}"
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}"

    KAFKA_BOOTSTRAP_SERVERS: str = "localhost:9092"
    KAFKA_MARKET_DATA_TOPIC: str = "market_data"
    KAFKA_ORDER_TOPIC: str = "orders"
    KAFKA_ALERT_TOPIC: str = "alerts"

    SECRET_KEY: str = "change-this-to-a-very-long-secure-random-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    JWT_SECRET_KEY: str = "jwt-secret-change-in-production"
    JWT_ALGORITHM: str = "RS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 15

    ENCRYPTION_KEY: str = "encryption-key-change-in-production"

    BROKER_API_TIMEOUT: int = 30
    MAX_RETRIES: int = 3
    RATE_LIMIT_PER_MINUTE: int = 100

    WS_HEARTBEAT_INTERVAL: int = 30
    MAX_WS_CONNECTIONS: int = 10000

    SENTRY_DSN: Optional[str] = None
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/titan.log"

    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]

    MARKET_DATA_PROVIDER: str = "polygon"  # polygon, iqfeed, bloomberg, reuters
    ORDER_ROUTING: str = "smart"  # smart, direct, darkpool
    FIX_ENGINE_ENABLED: bool = True

    AI_MODEL_PATH: str = "models/trading_ai"
    GPU_ENABLED: bool = True
    XAI_ENABLED: bool = True

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

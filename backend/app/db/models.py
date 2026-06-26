import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Integer, Boolean, DateTime, Text, Enum, ForeignKey, JSON, Numeric, LargeBinary
from sqlalchemy.dialects.postgresql import UUID, JSONB, ARRAY
from sqlalchemy.orm import relationship
from app.db.base import Base
import enum


class OrderSide(str, enum.Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderType(str, enum.Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"
    STOP = "STOP"
    STOP_LIMIT = "STOP_LIMIT"
    TRAILING_STOP = "TRAILING_STOP"
    OCO = "OCO"  # One-Cancels-Other
    BRACKET = "BRACKET"
    ICEBERG = "ICEBERG"
    TWAP = "TWAP"
    VWAP = "VWAP"  # Volume-Weighted Average Price


class OrderStatus(str, enum.Enum):
    PENDING = "PENDING"
    SUBMITTED = "SUBMITTED"
    PARTIALLY_FILLED = "PARTIALLY_FILLED"
    FILLED = "FILLED"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"
    FAILED = "FAILED"


class TimeInForce(str, enum.Enum):
    DAY = "DAY"
    GTC = "GTC"  # Good Till Cancelled
    IOC = "IOC"  # Immediate or Cancel
    FOK = "FOK"  # Fill or Kill
    GTD = "GTD"  # Good Till Date


class AssetClass(str, enum.Enum):
    EQUITY = "EQUITY"
    OPTION = "OPTION"
    FUTURE = "FUTURE"
    FOREX = "FOREX"
    CRYPTO = "CRYPTO"
    BOND = "BOND"
    ETF = "ETF"
    COMMODITY = "COMMODITY"
    INDEX = "INDEX"


class Broker(str, enum.Enum):
    INTERACTIVE_BROKERS = "INTERACTIVE_BROKERS"
    CHARLES_SCHWAB = "CHARLES_SCHWAB"
    TD_AMERITRADE = "TD_AMERITRADE"
    ALPACA = "ALPACA"
    TRADIER = "TRADIER"
    OANDA = "OANDA"
    BINANCE = "BINANCE"
    COINBASE = "COINBASE"
    KRAKEN = "KRAKEN"
    BYBIT = "BYBIT"
    DERIBIT = "DERIBIT"
    CUSTOM_FIX = "CUSTOM_FIX"
    DUMMY = "DUMMY"


def generate_uuid():
    return str(uuid.uuid4())


def utcnow():
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100))
    roles = Column(ARRAY(String), default=["trader"])
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    mfa_enabled = Column(Boolean, default=False)
    mfa_secret = Column(String(100))
    api_keys = Column(JSONB, default=[])
    preferences = Column(JSONB, default={})
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)
    last_login_at = Column(DateTime(timezone=True))

    accounts = relationship("Account", back_populates="user")
    watchlists = relationship("Watchlist", back_populates="user")
    alerts = relationship("Alert", back_populates="user")
    orders = relationship("Order", back_populates="user")
    positions = relationship("Position", back_populates="user")


class Account(Base):
    __tablename__ = "accounts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    broker = Column(Enum(Broker), nullable=False)
    account_name = Column(String(100))
    account_number = Column(String(100), index=True)
    account_type = Column(String(50), default="margin")
    currency = Column(String(3), default="USD")
    leverage = Column(Float, default=1.0)
    is_paper = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    credentials_encrypted = Column(JSONB, default={})
    balance = Column(Numeric(20, 8), default=0)
    equity = Column(Numeric(20, 8), default=0)
    buying_power = Column(Numeric(20, 8), default=0)
    margin_used = Column(Numeric(20, 8), default=0)
    pnl_daily = Column(Numeric(20, 8), default=0)
    pnl_total = Column(Numeric(20, 8), default=0)
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    user = relationship("User", back_populates="accounts")
    orders = relationship("Order", back_populates="account")
    positions = relationship("Position", back_populates="account")


class Symbol(Base):
    __tablename__ = "symbols"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String(20), nullable=False, index=True)
    name = Column(String(255))
    asset_class = Column(Enum(AssetClass), nullable=False)
    exchange = Column(String(50))
    currency = Column(String(3), default="USD")
    sector = Column(String(100))
    industry = Column(String(100))
    is_active = Column(Boolean, default=True)
    tick_size = Column(Float, default=0.01)
    lot_size = Column(Float, default=1.0)
    min_notional = Column(Float, default=0)
    max_leverage = Column(Float, default=1.0)
    margin_required = Column(Float, default=0)
    shortable = Column(Boolean, default=True)
    options_available = Column(Boolean, default=False)
    futures_available = Column(Boolean, default=False)
    metadata = Column(JSONB, default={})
    created_at = Column(DateTime(timezone=True), default=utcnow)

    positions = relationship("Position", back_populates="symbol")


class Order(Base):
    __tablename__ = "orders"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    account_id = Column(UUID(as_uuid=True), ForeignKey("accounts.id"), nullable=False)
    symbol = Column(String(20), nullable=False, index=True)
    side = Column(Enum(OrderSide), nullable=False)
    order_type = Column(Enum(OrderType), nullable=False)
    status = Column(Enum(OrderStatus), default=OrderStatus.PENDING)
    quantity = Column(Numeric(20, 8), nullable=False)
    filled_quantity = Column(Numeric(20, 8), default=0)
    price = Column(Numeric(20, 8))
    stop_price = Column(Numeric(20, 8))
    limit_price = Column(Numeric(20, 8))
    avg_fill_price = Column(Numeric(20, 8))
    time_in_force = Column(Enum(TimeInForce), default=TimeInForce.DAY)
    iceberg_qty = Column(Numeric(20, 8))
    trailing_stop_distance = Column(Float)
    trailing_stop_step = Column(Float)
    oco_group_id = Column(String(100))
    bracket_tp_price = Column(Numeric(20, 8))
    bracket_sl_price = Column(Numeric(20, 8))
    client_order_id = Column(String(100))
    exchange_order_id = Column(String(100))
    broker_order_id = Column(String(100))
    reject_reason = Column(Text)
    commission = Column(Numeric(20, 8), default=0)
    strategy_id = Column(String(100))
    tags = Column(ARRAY(String), default=[])
    notes = Column(Text)
    is_simulated = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)
    executed_at = Column(DateTime(timezone=True))

    user = relationship("User", back_populates="orders")
    account = relationship("Account", back_populates="orders")
    fills = relationship("Fill", back_populates="order")


class Fill(Base):
    __tablename__ = "fills"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.id"), nullable=False)
    fill_price = Column(Numeric(20, 8), nullable=False)
    fill_quantity = Column(Numeric(20, 8), nullable=False)
    fill_time = Column(DateTime(timezone=True), nullable=False)
    exchange = Column(String(50))
    liquidity = Column(String(20))  # maker / taker
    commission = Column(Numeric(20, 8), default=0)
    created_at = Column(DateTime(timezone=True), default=utcnow)

    order = relationship("Order", back_populates="fills")


class Position(Base):
    __tablename__ = "positions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    account_id = Column(UUID(as_uuid=True), ForeignKey("accounts.id"), nullable=False)
    symbol_id = Column(UUID(as_uuid=True), ForeignKey("symbols.id"), nullable=False)
    symbol = Column(String(20), nullable=False, index=True)
    direction = Column(String(10), nullable=False)  # LONG / SHORT
    quantity = Column(Numeric(20, 8), nullable=False)
    avg_entry_price = Column(Numeric(20, 8), nullable=False)
    current_price = Column(Numeric(20, 8))
    mark_price = Column(Numeric(20, 8))
    liquidation_price = Column(Numeric(20, 8))
    unrealized_pnl = Column(Numeric(20, 8), default=0)
    realized_pnl = Column(Numeric(20, 8), default=0)
    total_pnl = Column(Numeric(20, 8), default=0)
    pnl_percent = Column(Float, default=0)
    margin_used = Column(Numeric(20, 8), default=0)
    leverage = Column(Float, default=1.0)
    stop_loss = Column(Numeric(20, 8))
    take_profit = Column(Numeric(20, 8))
    trailing_stop_active = Column(Boolean, default=False)
    trailing_stop_distance = Column(Float)
    opened_at = Column(DateTime(timezone=True))
    closed_at = Column(DateTime(timezone=True))
    is_open = Column(Boolean, default=True)
    duration = Column(Integer, default=0)  # in seconds
    strategy_id = Column(String(100))
    tags = Column(ARRAY(String), default=[])
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    user = relationship("User", back_populates="positions")
    account = relationship("Account", back_populates="positions")
    symbol_rel = relationship("Symbol", back_populates="positions")


class Watchlist(Base):
    __tablename__ = "watchlists"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    name = Column(String(100), nullable=False)
    symbols = Column(ARRAY(String), default=[])
    is_default = Column(Boolean, default=False)
    sort_order = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    user = relationship("User", back_populates="watchlists")


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    symbol = Column(String(20), nullable=False)
    name = Column(String(255))
    alert_type = Column(String(50), nullable=False)  # price, technical, news, economic, custom
    condition = Column(String(50))  # above, below, crosses, between, etc.
    value = Column(Float)
    secondary_value = Column(Float)
    indicator = Column(String(50))
    timeframe = Column(String(10), default="1d")
    message = Column(Text)
    is_active = Column(Boolean, default=True)
    is_triggered = Column(Boolean, default=False)
    notify_email = Column(Boolean, default=False)
    notify_sms = Column(Boolean, default=False)
    notify_push = Column(Boolean, default=True)
    notify_webhook = Column(String(500))
    cooldown_minutes = Column(Integer, default=0)
    last_triggered_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    user = relationship("User", back_populates="alerts")


class TradeJournal(Base):
    __tablename__ = "trade_journal"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    order_id = Column(UUID(as_uuid=True), ForeignKey("orders.id"))
    symbol = Column(String(20), nullable=False)
    direction = Column(String(10), nullable=False)
    entry_price = Column(Numeric(20, 8), nullable=False)
    exit_price = Column(Numeric(20, 8))
    quantity = Column(Numeric(20, 8), nullable=False)
    pnl = Column(Numeric(20, 8))
    pnl_percent = Column(Float)
    fees = Column(Numeric(20, 8), default=0)
    entry_date = Column(DateTime(timezone=True), nullable=False)
    exit_date = Column(DateTime(timezone=True))
    duration = Column(String(50))
    strategy = Column(String(100))
    setup_type = Column(String(100))
    market_structure = Column(Text)
    smc_concepts = Column(JSONB, default={})  # order blocks, FVG, breaker blocks, etc.
    trade_rationale = Column(Text)
    mistakes = Column(Text)
    lessons_learned = Column(Text)
    emotional_state = Column(String(50))
    tags = Column(ARRAY(String), default=[])
    screenshot_path = Column(String(500))
    rating = Column(Integer)  # 1-5 stars
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    user = relationship("User")
    order = relationship("Order")


class Strategy(Base):
    __tablename__ = "strategies"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    strategy_type = Column(String(50))  # custom, ai_generated, template
    entry_logic = Column(JSONB, default={})
    exit_logic = Column(JSONB, default={})
    risk_management = Column(JSONB, default={})
    position_sizing = Column(JSONB, default={})
    indicators = Column(JSONB, default=[])
    timeframes = Column(ARRAY(String), default=[])
    asset_classes = Column(ARRAY(String), default=[])
    is_active = Column(Boolean, default=True)
    is_published = Column(Boolean, default=False)
    version = Column(String(20), default="1.0")
    backtest_results = Column(JSONB, default={})
    performance_metrics = Column(JSONB, default={})
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    user = relationship("User")


class BacktestResult(Base):
    __tablename__ = "backtest_results"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    strategy_id = Column(UUID(as_uuid=True), ForeignKey("strategies.id"), nullable=False)
    symbol = Column(String(20), nullable=False)
    timeframe = Column(String(10), nullable=False)
    start_date = Column(DateTime(timezone=True), nullable=False)
    end_date = Column(DateTime(timezone=True), nullable=False)
    initial_capital = Column(Numeric(20, 8), nullable=False)
    final_capital = Column(Numeric(20, 8))
    total_trades = Column(Integer, default=0)
    winning_trades = Column(Integer, default=0)
    losing_trades = Column(Integer, default=0)
    win_rate = Column(Float, default=0)
    profit_factor = Column(Float, default=0)
    max_drawdown = Column(Float, default=0)
    max_drawdown_pct = Column(Float, default=0)
    sharpe_ratio = Column(Float, default=0)
    sortino_ratio = Column(Float, default=0)
    calmar_ratio = Column(Float, default=0)
    total_return = Column(Float, default=0)
    total_return_pct = Column(Float, default=0)
    avg_win = Column(Float, default=0)
    avg_loss = Column(Float, default=0)
    expectancy = Column(Float, default=0)
    trades = Column(JSONB, default=[])
    equity_curve = Column(JSONB, default=[])
    monthly_returns = Column(JSONB, default=[])
    created_at = Column(DateTime(timezone=True), default=utcnow)


class MarketData(Base):
    __tablename__ = "market_data"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String(20), nullable=False, index=True)
    timeframe = Column(String(10), nullable=False, index=True)
    timestamp = Column(DateTime(timezone=True), nullable=False, index=True)
    open = Column(Numeric(20, 8), nullable=False)
    high = Column(Numeric(20, 8), nullable=False)
    low = Column(Numeric(20, 8), nullable=False)
    close = Column(Numeric(20, 8), nullable=False)
    volume = Column(Numeric(20, 8), nullable=False)
    vwap = Column(Numeric(20, 8))
    number_of_trades = Column(Integer)
    tick_volume = Column(Integer)
    spread = Column(Float)
    created_at = Column(DateTime(timezone=True), default=utcnow)

    __table_args__ = (
        {"postgresql_partition_by": "RANGE (timestamp)"},
    )


class PerformanceSnapshot(Base):
    __tablename__ = "performance_snapshots"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    account_id = Column(UUID(as_uuid=True), ForeignKey("accounts.id"), nullable=False)
    timestamp = Column(DateTime(timezone=True), nullable=False, index=True)
    total_value = Column(Numeric(20, 8))
    cash_balance = Column(Numeric(20, 8))
    invested = Column(Numeric(20, 8))
    unrealized_pnl = Column(Numeric(20, 8))
    realized_pnl = Column(Numeric(20, 8))
    daily_pnl = Column(Numeric(20, 8))
    weekly_pnl = Column(Numeric(20, 8))
    monthly_pnl = Column(Numeric(20, 8))
    yearly_pnl = Column(Numeric(20, 8))
    total_return_pct = Column(Float)
    daily_return_pct = Column(Float)
    created_at = Column(DateTime(timezone=True), default=utcnow)


class AITradeSignal(Base):
    __tablename__ = "ai_trade_signals"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    symbol = Column(String(20), nullable=False, index=True)
    signal_type = Column(String(50), nullable=False)  # LONG, SHORT, NEUTRAL
    confidence_score = Column(Float, nullable=False)
    entry_price = Column(Numeric(20, 8))
    target_price = Column(Numeric(20, 8))
    stop_loss = Column(Numeric(20, 8))
    timeframe = Column(String(10))
    strategy = Column(String(100))
    model_name = Column(String(100))
    features_used = Column(JSONB, default=[])
    prediction = Column(JSONB, default={})
    xai_explanation = Column(JSONB, default={})  # Explainable AI output
    market_context = Column(JSONB, default={})
    risk_score = Column(Float)
    expiry = Column(DateTime(timezone=True))
    is_active = Column(Boolean, default=True)
    was_acted_upon = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=utcnow)

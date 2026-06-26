# API Reference

Base URL: `/api/v1`

## Authentication

### POST /auth/login
Authenticate and receive tokens.

```json
{
  "username": "trader",
  "password": "********"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGci...",
  "refresh_token": "eyJhbGci...",
  "token_type": "bearer",
  "expires_in": 1800
}
```

### POST /auth/register
Create new user account.

### POST /auth/refresh
Refresh access token using refresh token.

### GET /auth/me
Get current user profile.

## Market Data

### GET /market/ohlcv/{symbol}
Get OHLCV data.

**Parameters:**
- `symbol`: Stock/crypto symbol
- `timeframe`: 1m, 5m, 15m, 1h, 4h, 1d, 1w
- `limit`: Number of bars (max 1000)
- `start`: Start datetime
- `end`: End datetime

### GET /market/quote/{symbol}
Get real-time quote.

### GET /market/orderbook/{symbol}
Get order book with configurable depth.

## Trading

### POST /trade/order
Place a new order.

```json
{
  "symbol": "AAPL",
  "side": "BUY",
  "order_type": "MARKET",
  "quantity": 100,
  "time_in_force": "DAY"
}
```

### DELETE /trade/order/{order_id}
Cancel an existing order.

### GET /trade/orders
Get order history with optional filters.

### GET /trade/positions
Get current open positions.

## Analysis

### POST /analysis/smc
Smart Money Concepts analysis.

### POST /analysis/volume-profile
Volume Profile analysis with configurable value area.

### POST /analysis/order-flow
Order flow analysis with delta and footprints.

### POST /analysis/indicators
Technical indicators computation.

## AI Services

### GET /ai/signals
Get AI trade signals for a symbol.

### POST /ai/predict
Get price predictions with confidence intervals.

### POST /ai/sentiment
Get sentiment analysis for symbols.

### POST /ai/assistant/chat
Chat with AI trading assistant.

## Portfolio

### GET /portfolio/summary
Portfolio performance summary.

### GET /portfolio/allocation
Asset allocation breakdown.

### GET /portfolio/risk
Portfolio risk metrics.

## WebSocket Endpoints

### WS /ws/market/{symbol}
Real-time market data streaming.

### WS /ws/orders
Real-time order status updates.

### WS /ws/alerts
Real-time alert notifications.

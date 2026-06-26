# WebSocket API Documentation

## Connection

WebSocket endpoint: `ws://localhost:8000/ws`

### Authentication
Send JWT token after connection:
```json
{
  "type": "auth",
  "token": "eyJhbGci..."
}
```

## Market Data Stream

Subscribe to real-time market data:
```json
{
  "type": "subscribe",
  "channel": "market",
  "symbols": ["AAPL", "MSFT", "SPY"]
}
```

### Data Format
```json
{
  "type": "quote",
  "symbol": "AAPL",
  "bid": 195.50,
  "ask": 195.53,
  "last": 195.52,
  "volume": 12500000,
  "timestamp": "2026-06-26T14:30:00Z"
}
```

## Order Updates

```json
{
  "type": "order_update",
  "order_id": "abc-123",
  "status": "FILLED",
  "filled_quantity": 100,
  "avg_fill_price": 195.50
}
```

## Alert Notifications

```json
{
  "type": "alert",
  "alert_id": "alert-456",
  "symbol": "AAPL",
  "message": "Price crossed above $200",
  "current_price": 201.50,
  "timestamp": "2026-06-26T14:30:00Z"
}
```

## Heartbeat

Server sends heartbeat every 30 seconds:
```json
{
  "type": "heartbeat",
  "timestamp": "2026-06-26T14:30:00Z"
}
```

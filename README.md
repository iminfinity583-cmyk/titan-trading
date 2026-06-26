# Titan Trading Platform

Enterprise-grade AI-powered trading platform with Direct Market Access, advanced analytics, and intelligent automation.

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (React + Vite)                    │
│  Dashboard │ Trading │ Analytics │ Portfolio │ AI Assistant   │
└──────────┬──────────────────────────────────────┬────────────┘
           │ HTTP/WS                              │
┌──────────┴──────────────────────────────────────┴────────────┐
│              API Gateway (FastAPI + WebSockets)               │
│  Auth │ Market Data │ Trading │ Analytics │ AI │ Risk │ News  │
└──────────┬──────────────────────────────────────┬────────────┘
           │                                      │
┌──────────┴──────────┐  ┌────────────────────────┴────────────┐
│   Message Queue     │  │         Data Layer                  │
│   (Kafka/Redis)     │  │  PostgreSQL │ Redis │ TimescaleDB    │
└─────────────────────┘  └─────────────────────────────────────┘
```

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 20+
- Docker & Docker Compose
- PostgreSQL 16
- Redis 7

### Installation

```bash
# Clone the repository
git clone https://github.com/your-org/titan-trading.git
cd titan-trading

# Install dependencies
make install

# Start development environment
make dev
```

The platform will be available at:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/v1/docs
- **Grafana**: http://localhost:3000 (admin/titan_admin)

### Docker Deployment

```bash
# Build and start all services
make docker-up

# Deploy to Kubernetes
make deploy
```

## Key Features

- **Direct Market Access** via broker APIs (IBKR, Alpaca, Binance, etc.)
- **Real-time Market Data** with WebSocket streaming
- **Advanced Charting** with multi-timeframe analysis
- **Smart Money Concepts**: Order blocks, FVG, breaker blocks, liquidity zones
- **ICT Concepts**: Market structure, premium/discount zones, mitigation blocks
- **Volume Profile** & Market Profile analysis
- **Order Flow** with footprint charts and delta analysis
- **AI-Powered Trade Ideas** with confidence scores and XAI explanations
- **Custom Strategy Builder** with visual editor
- **Backtesting Engine** with comprehensive metrics
- **Paper Trading** for risk-free strategy testing
- **Portfolio Analytics** with risk metrics (VaR, Sharpe, Sortino)
- **Risk Management** with configurable limits
- **Trade Journal** with SMC tagging
- **AI Assistant** for natural language market queries
- **Market Scanner & Screener**
- **Economic Calendar & News Sentiment**
- **Multi-device & Cloud Sync**
- **Role-Based Access Control**
- **Comprehensive Audit Logging**

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | Python, FastAPI, SQLAlchemy, Celery |
| Frontend | React, TypeScript, Vite, Tailwind CSS |
| Database | PostgreSQL 16, TimescaleDB |
| Cache | Redis 7 |
| Queue | Apache Kafka |
| AI/ML | PyTorch, Transformers, scikit-learn |
| Infrastructure | Docker, Kubernetes, Terraform |
| Monitoring | Prometheus, Grafana, Sentry |
| Protocols | REST, WebSocket, FIX |

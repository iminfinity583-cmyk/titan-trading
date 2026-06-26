# Risk Management Guide

## Overview

The Titan platform provides comprehensive risk management tools to protect capital and ensure disciplined trading.

## Position Sizing

### Fixed Fractional
Risk a fixed percentage of account per trade:
```
Position Size = (Account × Risk%) / (Entry - Stop Loss)
```

### Kelly Criterion
Optimal position sizing based on win rate and risk/reward:
```
f* = (bp - q) / b
where:
b = net odds received on the wager
p = probability of winning
q = probability of losing (1 - p)
```

## Risk Limits

### Configurable Limits
| Parameter | Default | Description |
|-----------|---------|-------------|
| Max Position Size | $100,000 | Single position notional cap |
| Max Leverage | 10x | Maximum account leverage |
| Max Daily Loss | $50,000 | Daily loss limit (auto-stop) |
| Max Drawdown | 20% | Maximum account drawdown |
| Max Open Positions | 20 | Concurrent position limit |

## Stop Loss Strategies

### ATR-Based Stops
```
Stop Distance = ATR × Multiplier(1.5-3)
```

### Structure-Based Stops
- Below last swing low (longs)
- Above last swing high (shorts)
- Below order block (longs)
- Above order block (shorts)

### Volatility-Adjusted Stops
- Wider stops in high volatility
- Tighter stops in low volatility
- Based on Bollinger Band width

## Portfolio Risk Metrics

### Value at Risk (VaR)
- 95% VaR: Maximum expected loss with 95% confidence
- 99% VaR: Maximum expected loss with 99% confidence

### Risk Ratios
- **Sharpe Ratio**: Risk-adjusted return (> 1.5 good)
- **Sortino Ratio**: Downside risk-adjusted return
- **Calmar Ratio**: Return to max drawdown

### Correlation Management
- Maximum sector exposure: 40%
- Maximum single position: 10%
- Diversification across uncorrelated assets

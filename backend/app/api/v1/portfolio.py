from fastapi import APIRouter, Depends
from app.schemas.portfolio import PortfolioSummary, PortfolioAllocation, PortfolioRisk
from app.services.portfolio.analytics import portfolio_analytics
from app.services.risk.manager import risk_manager
from app.core.security import get_current_user
from app.db.redis_cache import redis_client

router = APIRouter(prefix="/portfolio", tags=["Portfolio"])


@router.get("/summary", response_model=PortfolioSummary)
async def get_portfolio_summary(username: str = Depends(get_current_user)):
    positions = []
    account = {"balance": 100000, "buying_power": 50000, "margin_used": 0, "currency": "USD", "pnl_total": 1500}
    return await portfolio_analytics.get_summary(positions, account)


@router.get("/allocation", response_model=PortfolioAllocation)
async def get_portfolio_allocation(username: str = Depends(get_current_user)):
    positions = []
    return await portfolio_analytics.get_allocation(positions)


@router.get("/risk", response_model=PortfolioRisk)
async def get_portfolio_risk(username: str = Depends(get_current_user)):
    positions = []
    equity_curve = [100000, 100500, 101200, 100800, 102000, 101500, 103000]
    metrics = await risk_manager.calculate_metrics(positions, equity_curve)
    risk_dict = metrics.model_dump()
    return PortfolioRisk(**risk_dict)

from fastapi import APIRouter, Depends
from app.schemas.risk import RiskLimits, RiskMetrics, RiskAlert
from app.services.risk.manager import risk_manager
from app.core.security import get_current_user

router = APIRouter(prefix="/risk", tags=["Risk Management"])


@router.get("/limits", response_model=RiskLimits)
async def get_risk_limits(username: str = Depends(get_current_user)):
    limits = risk_manager.user_limits.get(username, risk_manager.default_limits)
    return limits


@router.put("/limits", response_model=RiskLimits)
async def update_risk_limits(limits: RiskLimits, username: str = Depends(get_current_user)):
    risk_manager.user_limits[username] = limits
    return limits

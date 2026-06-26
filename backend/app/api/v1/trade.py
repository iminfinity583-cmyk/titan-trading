from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional
from app.schemas.trade import OrderRequest, OrderResponse, PositionResponse, CancelOrderRequest, ModifyOrderRequest
from app.services.trading.execution import order_execution_engine
from app.core.security import get_current_user
from app.db.redis_cache import redis_client

router = APIRouter(prefix="/trade", tags=["Trading"])


@router.post("/order", response_model=dict)
async def place_order(order: OrderRequest, username: str = Depends(get_current_user)):
    result = await order_execution_engine.execute_order(order.model_dump())
    return result


@router.delete("/order/{order_id}", response_model=dict)
async def cancel_order(order_id: str, username: str = Depends(get_current_user)):
    result = await order_execution_engine.cancel_order(order_id)
    return result


@router.patch("/order/{order_id}", response_model=dict)
async def modify_order(order_id: str, modifications: ModifyOrderRequest, username: str = Depends(get_current_user)):
    result = await order_execution_engine.modify_order(order_id, modifications.model_dump(exclude_none=True))
    return result


@router.get("/orders", response_model=List[OrderResponse])
async def get_orders(username: str = Depends(get_current_user), symbol: Optional[str] = None, status: Optional[str] = None):
    keys = await redis_client.keys("order:*")
    orders = []
    for key in keys:
        data = await redis_client.hgetall(key)
        if data:
            order_data = data.get("data", {})
            if isinstance(order_data, dict):
                orders.append(OrderResponse(**order_data))
    if symbol:
        orders = [o for o in orders if o.symbol == symbol]
    if status:
        orders = [o for o in orders if o.status == status]
    return orders


@router.get("/positions", response_model=List[PositionResponse])
async def get_positions(username: str = Depends(get_current_user)):
    keys = await redis_client.keys("position:*")
    positions = []
    for key in keys:
        data = await redis_client.hgetall(key)
        if data:
            pos_data = data.get("data", {})
            if isinstance(pos_data, dict):
                positions.append(PositionResponse(**pos_data))
    return positions

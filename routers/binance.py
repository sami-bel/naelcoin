from fastapi import APIRouter
from schemas.binance_order import BinanceOrderRequest
from services.binance_service import place_order

router = APIRouter()

@router.post("/place")
def execute_order(order: BinanceOrderRequest):
    return place_order(
        symbol=order.symbol,
        side=order.side,
        quantity=order.quantity,
        price=order.price,
        type=order.type
    )

from fastapi import APIRouter
from schemas.order import OrderCreate
from services.order_service import save_order

router = APIRouter()

@router.post("/")
def place_order(order: OrderCreate):
    return save_order(order)

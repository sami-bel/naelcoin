from db import SessionLocal
from models import Order
from schemas.order import OrderCreate

def save_order(order_data: OrderCreate):
    db = SessionLocal()
    db_order = Order(**order_data.dict())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    db.close()
    return db_order

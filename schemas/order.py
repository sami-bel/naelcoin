from pydantic import BaseModel

class OrderCreate(BaseModel):
    symbol: str
    side: str
    price: float
    volume: float

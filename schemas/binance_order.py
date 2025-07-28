from pydantic import BaseModel

class BinanceOrderRequest(BaseModel):
    symbol: str
    side: str
    quantity: float
    price: float | None = None
    type: str = "MARKET"

from pydantic import BaseModel

class SignalResponse(BaseModel):
    symbol: str
    rsi: float
    ema20: float
    ema50: float
    bb_mavg: float
    signal: str

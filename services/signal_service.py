import yfinance as yf
import ta
import pandas as pd
from schemas.signal import SignalResponse
from utils.strategies import evaluate_strategies

class SignalService:
    def analyze(self, symbol: str) -> SignalResponse:
        df = yf.download(symbol, period="30d", interval="15m")
        df.dropna(inplace=True)
        return evaluate_strategies(df, symbol)

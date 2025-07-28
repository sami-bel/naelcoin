from binance.client import Client
import os

BINANCE_API_KEY = os.getenv("BINANCE_API_KEY", "your_api_key")
BINANCE_SECRET_KEY = os.getenv("BINANCE_SECRET_KEY", "your_api_secret")

client = Client(api_key=BINANCE_API_KEY, api_secret=BINANCE_SECRET_KEY)

def place_order(symbol: str, side: str, quantity: float, price: float = None, type: str = "MARKET"):
    try:
        if type == "LIMIT" and price:
            order = client.create_order(
                symbol=symbol,
                side=side,
                type=type,
                timeInForce='GTC',
                quantity=quantity,
                price=str(price)
            )
        else:
            order = client.create_order(
                symbol=symbol,
                side=side,
                type=type,
                quantity=quantity
            )
        return order
    except Exception as e:
        return {"error": str(e)}

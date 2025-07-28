from schemas.signal import SignalResponse
import ta

def evaluate_strategies(df, symbol):
    df['rsi'] = ta.momentum.RSIIndicator(df['Close'], window=14).rsi()
    df['ema20'] = ta.trend.EMAIndicator(df['Close'], window=20).ema_indicator()
    df['ema50'] = ta.trend.EMAIndicator(df['Close'], window=50).ema_indicator()
    df['bb_bbm'] = ta.volatility.BollingerBands(df['Close']).bollinger_mavg()

    latest = df.iloc[-1]

    # Exemple de stratégie combinée
    if latest['rsi'] < 30 and latest['Close'] > latest['ema20']:
        signal = "buy"
    elif latest['rsi'] > 70:
        signal = "sell"
    else:
        signal = "hold"

    return SignalResponse(
        symbol=symbol,
        rsi=round(latest["rsi"], 2),
        ema20=round(latest["ema20"], 2),
        ema50=round(latest["ema50"], 2),
        bb_mavg=round(latest["bb_bbm"], 2),
        signal=signal
    )

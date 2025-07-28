from apscheduler.schedulers.background import BackgroundScheduler
from services.signal_service import SignalService

scheduler = BackgroundScheduler()

def scan_market():
    service = SignalService()
    watchlist = ["FET-USD", "INJ-USD", "TON-USD"]
    for symbol in watchlist:
        signal = service.analyze(symbol)
        print(f"[SCAN] {symbol} ➝ {signal.signal}")

def start():
    scheduler.add_job(scan_market, 'interval', minutes=15)
    scheduler.start()

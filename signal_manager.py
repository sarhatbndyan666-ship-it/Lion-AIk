from datetime import datetime


def create_signal(direction, timeframe, zone_low, zone_high):
    if direction not in ("BUY", "SELL"):
        return None

    return {
        "strategy": "SNRZ PO2",
        "symbol": "XAUUSD",
        "direction": direction,
        "timeframe": timeframe,
        "zone_low": zone_low,
        "zone_high": zone_high,
        "created_at": datetime.utcnow().isoformat(),
        "status": "PREPARE"
    }


def format_signal(signal):
    if not signal:
        return "No signal"

    direction = signal["direction"]

    return (
        f"LION AI - {direction}\n"
        f"Symbol: {signal['symbol']}\n"
        f"Strategy: {signal['strategy']}\n"
        f"Timeframe: {signal['timeframe']}\n"
        f"Zone: {signal['zone_low']} - {signal['zone_high']}\n"
        f"Action: Prepare to {direction}"
    )

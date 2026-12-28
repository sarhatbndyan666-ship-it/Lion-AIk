import MetaTrader5 as mt5
import pandas as pd

TIMEFRAMES = {
    "M1": mt5.TIMEFRAME_M1,
    "M5": mt5.TIMEFRAME_M5,
    "M15": mt5.TIMEFRAME_M15,
    "M30": mt5.TIMEFRAME_M30,
    "H1": mt5.TIMEFRAME_H1,
    "H4": mt5.TIMEFRAME_H4,
    "D1": mt5.TIMEFRAME_D1
}

def get_market_data(symbol="XAUUSD", count=300):
    if not mt5.initialize():
        return None

    data = {}

    for name, timeframe in TIMEFRAMES.items():
        rates = mt5.copy_rates_from_pos(
            symbol, timeframe, 0, count
        )

        if rates is not None:
            data[name] = pd.DataFrame(rates)

    mt5.shutdown()
    return data

def detect_po2(candles, zone_low, zone_high, direction):
    if len(candles) < 4:
        return False

    last_candle = candles[-1]

    if direction == "BUY":
        return (
            last_candle["low"] <= zone_high
            and last_candle["high"] >= zone_low
        )

    if direction == "SELL":
        return (
            last_candle["high"] >= zone_low
            and last_candle["low"] <= zone_high
        )

    return False

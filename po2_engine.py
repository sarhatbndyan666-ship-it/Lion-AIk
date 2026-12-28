
from po2_detector import PO2Detector, signal_to_dict


class PO2Engine:

    def __init__(self):
        self.detector = PO2Detector()
        self.timeframes = [
            "M1", "M5", "M15", "M30",
            "H1", "H4", "D1"
        ]

    def scan_timeframe(self, timeframe, points, direction,
                       zone_low, zone_high):

        if timeframe not in self.timeframes:
            return None

        signal = self.detector.detect(
            points=points,
            direction=direction,
            timeframe=timeframe,
            zone_low=zone_low,
            zone_high=zone_high
        )

        if signal is None:
            return None

        return signal_to_dict(signal)

    def scan_all(self, market_data):
        results = []

        for timeframe in self.timeframes:
            data = market_data.get(timeframe)

            if not data:
                continue

            signal = self.scan_timeframe(
                timeframe=timeframe,
                points=data.get("points", []),
                direction=data.get("direction", ""),
                zone_low=data.get("zone_low", 0),
                zone_high=data.get("zone_high", 0)
            )

            if signal:
                results.append(signal)

        return results

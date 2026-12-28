
from typing import List, Dict, Optional


class PO2ZoneDetector:

    def detect_zone(
        self,
        candles: List[Dict],
        direction: str,
        point_2_index: int,
        point_3_index: int
    ) -> Optional[Dict]:

        direction = direction.upper()

        if direction not in ("BUY", "SELL"):
            return None

        if not candles:
            return None

        if not (0 <= point_2_index < len(candles)):
            return None

        if not (0 <= point_3_index < len(candles)):
            return None

        if point_2_index >= point_3_index:
            return None

        p2 = candles[point_2_index]
        p3 = candles[point_3_index]

        if direction == "BUY":
            low = float(p2["low"])
            high = float(p2["high"])
        else:
            low = float(p2["low"])
            high = float(p2["high"])

        if low >= high:
            return None

        return {
            "direction": direction,
            "zone_low": low,
            "zone_high": high,
            "point_2_index": point_2_index,
            "point_3_index": point_3_index,
            "status": "WAITING_FOR_RETURN"
        }

    @staticmethod
    def is_price_in_zone(price: float, zone: Dict) -> bool:

        if not zone:
            return False

        try:
            price = float(price)
            low = float(zone["zone_low"])
            high = float(zone["zone_high"])
        except (TypeError, ValueError, KeyError):
            return False

        return low <= price <= high

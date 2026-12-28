
from dataclasses import dataclass
from typing import Optional, List, Dict, Any


@dataclass
class PO2Signal:
    direction: str
    timeframe: str
    zone_low: float
    zone_high: float
    point_1: float
    point_2: float
    point_3: float
    point_4: float
    status: str = "WAITING_FOR_ZONE"


class PO2Detector:

    def __init__(self, tolerance: float = 0.0):
        self.tolerance = max(0.0, tolerance)

    @staticmethod
    def _valid_price(value):
        try:
            value = float(value)
            return value > 0
        except (TypeError, ValueError):
            return False

    def detect(
        self,
        points: List[float],
        direction: str,
        timeframe: str,
        zone_low: float,
        zone_high: float
    ) -> Optional[PO2Signal]:

        direction = direction.upper()

        if direction not in ("BUY", "SELL"):
            return None

        if timeframe not in (
            "M1", "M5", "M15", "M30",
            "H1", "H4", "D1"
        ):
            return None

        if not isinstance(points, (list, tuple)) or len(points) != 4:
            return None

        values = list(points) + [zone_low, zone_high]

        if not all(self._valid_price(v) for v in values):
            return None

        p1, p2, p3, p4 = map(float, points)
        low = float(zone_low)
        high = float(zone_high)

        if low >= high:
            return None

        if direction == "BUY":
            valid_structure = p2 < p1 and p3 > p2
        else:
            valid_structure = p2 > p1 and p3 < p2

        if not valid_structure:
            return None

        if not (low <= p4 <= high):
            return None

        return PO2Signal(
            direction=direction,
            timeframe=timeframe,
            zone_low=low,
            zone_high=high,
            point_1=p1,
            point_2=p2,
            point_3=p3,
            point_4=p4,
            status="ZONE_TOUCHED"
        )


def signal_to_dict(signal: PO2Signal) -> Dict[str, Any]:
    if signal is None:
        return {}

    return {
        "strategy": "SNRZ PO2",
        "symbol": "XAUUSD",
        "direction": signal.direction,
        "timeframe": signal.timeframe,
        "zone_low": signal.zone_low,
        "zone_high": signal.zone_high,
        "point_1": signal.point_1,
        "point_2": signal.point_2,
        "point_3": signal.point_3,
        "point_4": signal.point_4,
        "status": signal.status
    }

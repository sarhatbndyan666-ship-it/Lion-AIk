
from typing import List, Dict


class SwingDetector:

    def __init__(self, left=3, right=3):
        self.left = left
        self.right = right

    def detect(self, candles: List[Dict]):
        swings = []

        if len(candles) < self.left + self.right + 1:
            return swings

        for i in range(self.left, len(candles) - self.right):
            current = candles[i]

            left = candles[i-self.left:i]
            right = candles[i+1:i+self.right+1]

            is_high = all(
                current["high"] > c["high"]
                for c in left + right
            )

            is_low = all(
                current["low"] < c["low"]
                for c in left + right
            )

            if is_high:
                swings.append({
                    "type": "HIGH",
                    "index": i,
                    "price": float(current["high"])
                })

            if is_low:
                swings.append({
                    "type": "LOW",
                    "index": i,
                    "price": float(current["low"])
                })

        return sorted(swings, key=lambda x: x["index"])

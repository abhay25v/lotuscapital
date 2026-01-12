import math
from typing import List, Dict, Any


class ScoringEngine:

    REQUIRED_FIELDS = {"ticker", "raw_score", "confidence", "sector"}

    def validate_input(self, predictions: List[Dict[str, Any]]):
        if not isinstance(predictions, list):
            raise TypeError("predictions must be a list")

        for p in predictions:
            if not isinstance(p, dict):
                raise TypeError("each prediction must be a dict")

            if not self.REQUIRED_FIELDS.issubset(p.keys()):
                raise ValueError("missing required prediction fields")

            if not isinstance(p["ticker"], str):
                raise TypeError("ticker must be string")

            if not isinstance(p["raw_score"], (int, float)):
                raise TypeError("raw_score must be numeric")

            if not isinstance(p["confidence"], (int, float)):
                raise TypeError("confidence must be numeric")

            if p["confidence"] < 0.0 or p["confidence"] > 1.0:
                raise ValueError("confidence must be between 0.0 and 1.0")

            if not isinstance(p["sector"], str):
                raise TypeError("sector must be string")

    def compute_sector_stats(self, predictions):
        sectors = {}
        for p in predictions:
            sectors.setdefault(p["sector"], []).append(p["raw_score"])

        stats = {}
        for sector, scores in sectors.items():
            if len(scores) == 0:
                stats[sector] = (None, None)
            else:
                mean = sum(scores) / len(scores)
                variance = sum((x - mean) ** 2 for x in scores) / len(scores)
                stddev = math.sqrt(variance)
                stats[sector] = (mean, stddev)

        return stats

    def score(self, predictions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        self.validate_input(predictions)
        sector_stats = self.compute_sector_stats(predictions)

        output = []

        for p in predictions:
            mean, stddev = sector_stats[p["sector"]]

            if stddev == 0 or stddev is None:
                normalized = None
            else:
                normalized = (p["raw_score"] - mean) / stddev

            excluded = False
            reason = None

            if normalized is None:
                excluded = True
                reason = "stddev_zero"
                final = 0.0
            else:
                adjusted = normalized * p["confidence"]

                if p["confidence"] < 0.3:
                    excluded = True
                    reason = "confidence < 0.3"

                if abs(normalized) < 0.5:
                    excluded = True
                    reason = "abs(normalized_score) < 0.5"

                final = adjusted

                if final > 3.0:
                    final = 3.0
                if final < -3.0:
                    final = -3.0

            output.append({
                "ticker": p["ticker"],
                "final_score": final,
                "sector": p["sector"],
                "excluded": excluded,
                "exclusion_reason": reason
            })

        return output

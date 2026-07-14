from decimal import Decimal
class GradingService:
    @staticmethod
    def calculate(marks, bands):
        for band in sorted(bands, key=lambda b: Decimal(str(b["min_score"])), reverse=True):
            if marks >= Decimal(str(band["min_score"])): return band["grade"], Decimal(str(band["points"]))
        return "F", Decimal("0")

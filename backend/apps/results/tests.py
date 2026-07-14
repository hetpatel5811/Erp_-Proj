from decimal import Decimal
from django.test import SimpleTestCase
from .services import GradingService

class GradingServiceTests(SimpleTestCase):
    def test_selects_highest_matching_band(self):
        grade, points = GradingService.calculate(Decimal("92"), [{"min_score": 85, "grade": "A", "points": 4}, {"min_score": 50, "grade": "C", "points": 2}])
        self.assertEqual((grade, points), ("A", Decimal("4")))

    def test_returns_failure_when_no_band_matches(self):
        grade, points = GradingService.calculate(Decimal("10"), [{"min_score": 50, "grade": "C", "points": 2}])
        self.assertEqual((grade, points), ("F", Decimal("0")))

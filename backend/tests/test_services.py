import pytest
from decimal import Decimal
from apps.results.services import GradingService

@pytest.mark.parametrize(("marks", "grade"), [(Decimal("90"), "A"), (Decimal("50"), "C"), (Decimal("20"), "F")])
def test_grading_service(marks, grade):
    value, points = GradingService.calculate(marks, [{"min_score": 85, "grade": "A", "points": 4}, {"min_score": 50, "grade": "C", "points": 2}])
    assert value == grade

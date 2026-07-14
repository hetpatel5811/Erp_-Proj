from django.db import models
from apps.core.models import TimeStampedUUIDModel
class GradingScheme(TimeStampedUUIDModel):
    name = models.CharField(max_length=128, unique=True); bands = models.JSONField(help_text="Descending minimum score, grade and points bands")
class ExamResult(TimeStampedUUIDModel):
    exam = models.ForeignKey("examinations.Exam", on_delete=models.CASCADE, related_name="results"); student = models.ForeignKey("students.Student", on_delete=models.CASCADE, related_name="exam_results"); marks = models.DecimalField(max_digits=7, decimal_places=2); grade = models.CharField(max_length=8, blank=True); grade_points = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    class Meta: constraints=[models.UniqueConstraint(fields=["exam", "student"], name="uq_exam_result")]; indexes=[models.Index(fields=["student", "grade"])]

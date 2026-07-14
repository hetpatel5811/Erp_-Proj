from django.db import models
from apps.core.models import TimeStampedUUIDModel
class Exam(TimeStampedUUIDModel):
    offering = models.ForeignKey("courses.CourseOffering", on_delete=models.CASCADE, related_name="exams"); name = models.CharField(max_length=128); starts_at = models.DateTimeField(); ends_at = models.DateTimeField(); maximum_marks = models.DecimalField(max_digits=7, decimal_places=2); classroom = models.ForeignKey("timetable.Classroom", on_delete=models.PROTECT); invigilators = models.ManyToManyField("faculty.Faculty", blank=True, related_name="invigilated_exams")
    class Meta: indexes = [models.Index(fields=["starts_at", "ends_at"])]

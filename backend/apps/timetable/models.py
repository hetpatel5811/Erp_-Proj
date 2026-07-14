from django.db import models
from apps.core.models import TimeStampedUUIDModel
class Classroom(TimeStampedUUIDModel):
    code = models.CharField(max_length=32, unique=True); building = models.CharField(max_length=100); capacity = models.PositiveIntegerField()
class TimetableSlot(TimeStampedUUIDModel):
    offering = models.ForeignKey("courses.CourseOffering", on_delete=models.CASCADE, related_name="timetable_slots"); classroom = models.ForeignKey(Classroom, on_delete=models.PROTECT); day_of_week = models.PositiveSmallIntegerField(); start_time = models.TimeField(); end_time = models.TimeField()
    class Meta: indexes = [models.Index(fields=["day_of_week", "start_time", "end_time"])]

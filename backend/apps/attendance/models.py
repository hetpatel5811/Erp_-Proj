from django.db import models
from apps.core.models import TimeStampedUUIDModel
class AttendanceSession(TimeStampedUUIDModel):
    offering = models.ForeignKey("courses.CourseOffering", on_delete=models.CASCADE, related_name="attendance_sessions"); held_on = models.DateField(); topic = models.CharField(max_length=255, blank=True)
    class Meta: constraints = [models.UniqueConstraint(fields=["offering", "held_on"], name="uq_attendance_session")]; indexes = [models.Index(fields=["offering", "held_on"])]
class AttendanceRecord(TimeStampedUUIDModel):
    class Status(models.TextChoices): PRESENT = "present", "Present"; ABSENT = "absent", "Absent"; LATE = "late", "Late"; EXCUSED = "excused", "Excused"
    session = models.ForeignKey(AttendanceSession, on_delete=models.CASCADE, related_name="records"); student = models.ForeignKey("students.Student", on_delete=models.CASCADE, related_name="attendance_records"); status = models.CharField(max_length=16, choices=Status.choices)
    class Meta: constraints = [models.UniqueConstraint(fields=["session", "student"], name="uq_attendance_record")]; indexes = [models.Index(fields=["student", "status"])]

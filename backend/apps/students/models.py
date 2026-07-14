from django.db import models
from apps.core.models import TimeStampedUUIDModel
class Student(TimeStampedUUIDModel):
    class Status(models.TextChoices): ACTIVE = "active", "Active"; SUSPENDED = "suspended", "Suspended"; GRADUATED = "graduated", "Graduated"; WITHDRAWN = "withdrawn", "Withdrawn"
    user = models.OneToOneField("accounts.User", on_delete=models.CASCADE, related_name="student_profile")
    roll_number = models.CharField(max_length=32, unique=True); enrollment_number = models.CharField(max_length=32, unique=True)
    date_of_birth = models.DateField(); gender = models.CharField(max_length=32); address = models.TextField(); guardian_name = models.CharField(max_length=160); guardian_phone = models.CharField(max_length=32)
    department = models.ForeignKey("departments.Department", on_delete=models.PROTECT, related_name="students"); semester = models.PositiveSmallIntegerField(); status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)
    class Meta: indexes = [models.Index(fields=["department", "semester", "status"]), models.Index(fields=["roll_number", "enrollment_number"])]

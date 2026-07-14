from django.db import models
from apps.core.models import TimeStampedUUIDModel
class Faculty(TimeStampedUUIDModel):
    user = models.OneToOneField("accounts.User", on_delete=models.CASCADE, related_name="faculty_profile")
    employee_id = models.CharField(max_length=32, unique=True); department = models.ForeignKey("departments.Department", on_delete=models.PROTECT, related_name="faculty")
    qualification = models.CharField(max_length=255); experience_years = models.DecimalField(max_digits=4, decimal_places=1, default=0); designation = models.CharField(max_length=100)
    class Meta: indexes = [models.Index(fields=["department", "employee_id"])]

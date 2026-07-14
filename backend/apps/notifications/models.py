from django.db import models
from apps.core.models import TimeStampedUUIDModel
class Notification(TimeStampedUUIDModel):
    class Type(models.TextChoices): ATTENDANCE="attendance", "Attendance"; EXAM="exam", "Exam"; FEE="fee", "Fee"; ACADEMIC="academic", "Academic"; SYSTEM="system", "System"
    recipient=models.ForeignKey("accounts.User", on_delete=models.CASCADE, related_name="notifications"); type=models.CharField(max_length=16, choices=Type.choices); title=models.CharField(max_length=255); body=models.TextField(); read_at=models.DateTimeField(null=True, blank=True); payload=models.JSONField(default=dict)
    class Meta: indexes=[models.Index(fields=["recipient", "read_at", "created_at"])]

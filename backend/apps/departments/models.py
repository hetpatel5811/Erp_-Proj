from django.db import models
from apps.core.models import TimeStampedUUIDModel
class Department(TimeStampedUUIDModel):
    code = models.CharField(max_length=16, unique=True); name = models.CharField(max_length=160, unique=True); description = models.TextField(blank=True)
    hod = models.ForeignKey("faculty.Faculty", null=True, blank=True, on_delete=models.SET_NULL, related_name="headed_departments")
    class Meta: indexes = [models.Index(fields=["code", "name"])]

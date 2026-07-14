from django.db import models
from apps.core.models import TimeStampedUUIDModel
class AnalyticsSnapshot(TimeStampedUUIDModel):
    key=models.CharField(max_length=64); scope=models.CharField(max_length=128, default="university"); period=models.DateField(); data=models.JSONField(); generated_at=models.DateTimeField(auto_now_add=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["key", "scope", "period"], name="uq_analytics_snapshot")]; indexes=[models.Index(fields=["key", "period"])]

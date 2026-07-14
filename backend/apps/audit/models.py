from django.db import models
from apps.core.models import TimeStampedUUIDModel
class AuditEvent(TimeStampedUUIDModel):
    actor=models.ForeignKey("accounts.User", null=True, blank=True, on_delete=models.SET_NULL, related_name="audit_events"); action=models.CharField(max_length=64); resource=models.CharField(max_length=64); object_id=models.UUIDField(null=True, blank=True); ip_address=models.GenericIPAddressField(null=True, blank=True); before=models.JSONField(null=True, blank=True); after=models.JSONField(null=True, blank=True)
    class Meta: indexes=[models.Index(fields=["resource", "object_id"]), models.Index(fields=["actor", "created_at"])]

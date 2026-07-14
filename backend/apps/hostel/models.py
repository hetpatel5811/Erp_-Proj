from django.db import models
from django.db.models import Q
from apps.core.models import TimeStampedUUIDModel
class HostelBuilding(TimeStampedUUIDModel): name=models.CharField(max_length=128, unique=True); gender=models.CharField(max_length=32)
class HostelRoom(TimeStampedUUIDModel): building=models.ForeignKey(HostelBuilding, on_delete=models.CASCADE, related_name="rooms"); number=models.CharField(max_length=24); capacity=models.PositiveIntegerField()
    
class Bed(TimeStampedUUIDModel): room=models.ForeignKey(HostelRoom, on_delete=models.CASCADE, related_name="beds"); label=models.CharField(max_length=24); active=models.BooleanField(default=True)
    
class HostelAllocation(TimeStampedUUIDModel):
    student=models.ForeignKey("students.Student", on_delete=models.CASCADE, related_name="hostel_allocations"); bed=models.ForeignKey(Bed, on_delete=models.PROTECT, related_name="allocations"); starts_on=models.DateField(); ends_on=models.DateField(null=True, blank=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["student"], condition=Q(ends_on__isnull=True), name="uq_active_student_hostel"), models.UniqueConstraint(fields=["bed"], condition=Q(ends_on__isnull=True), name="uq_active_bed_hostel")]

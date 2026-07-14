from django.db import models
from apps.core.models import TimeStampedUUIDModel
class FeeStructure(TimeStampedUUIDModel):
    department = models.ForeignKey("departments.Department", on_delete=models.CASCADE); semester = models.PositiveSmallIntegerField(); academic_year = models.CharField(max_length=9); amount = models.DecimalField(max_digits=12, decimal_places=2); due_date = models.DateField()
    class Meta: constraints=[models.UniqueConstraint(fields=["department", "semester", "academic_year"], name="uq_fee_structure")]
class Invoice(TimeStampedUUIDModel):
    class Status(models.TextChoices): OPEN="open", "Open"; PARTIAL="partial", "Partial"; PAID="paid", "Paid"; VOID="void", "Void"
    student=models.ForeignKey("students.Student", on_delete=models.PROTECT, related_name="invoices"); structure=models.ForeignKey(FeeStructure, on_delete=models.PROTECT); number=models.CharField(max_length=48, unique=True); amount=models.DecimalField(max_digits=12, decimal_places=2); due_date=models.DateField(); status=models.CharField(max_length=16, choices=Status.choices, default=Status.OPEN)
    class Meta: indexes=[models.Index(fields=["student", "status", "due_date"])]
class Payment(TimeStampedUUIDModel):
    invoice=models.ForeignKey(Invoice, on_delete=models.PROTECT, related_name="payments"); amount=models.DecimalField(max_digits=12, decimal_places=2); paid_at=models.DateTimeField(); reference=models.CharField(max_length=128, unique=True); method=models.CharField(max_length=32)

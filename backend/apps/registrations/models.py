from django.db import models
from apps.core.models import TimeStampedUUIDModel
class CourseRegistration(TimeStampedUUIDModel):
    class Status(models.TextChoices): REGISTERED = "registered", "Registered"; DROPPED = "dropped", "Dropped"
    student = models.ForeignKey("students.Student", on_delete=models.CASCADE, related_name="registrations"); offering = models.ForeignKey("courses.CourseOffering", on_delete=models.PROTECT, related_name="registrations"); status = models.CharField(max_length=16, choices=Status.choices, default=Status.REGISTERED)
    class Meta: constraints = [models.UniqueConstraint(fields=["student", "offering"], name="uq_registration")]; indexes = [models.Index(fields=["student", "status"])]

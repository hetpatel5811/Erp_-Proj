from django.db import models
from apps.core.models import TimeStampedUUIDModel
class Course(TimeStampedUUIDModel):
    code = models.CharField(max_length=24, unique=True); name = models.CharField(max_length=255); credits = models.DecimalField(max_digits=3, decimal_places=1)
    department = models.ForeignKey("departments.Department", on_delete=models.PROTECT, related_name="courses"); semester = models.PositiveSmallIntegerField(); capacity = models.PositiveIntegerField()
    prerequisites = models.ManyToManyField("self", symmetrical=False, blank=True, related_name="required_for")
    class Meta: indexes = [models.Index(fields=["department", "semester"])]
class CourseOffering(TimeStampedUUIDModel):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="offerings"); faculty = models.ForeignKey("faculty.Faculty", on_delete=models.PROTECT, related_name="offerings")
    academic_year = models.CharField(max_length=9); term = models.CharField(max_length=24); capacity = models.PositiveIntegerField()
    class Meta: constraints = [models.UniqueConstraint(fields=["course", "academic_year", "term"], name="uq_course_offering_term")]; indexes = [models.Index(fields=["academic_year", "term"])]

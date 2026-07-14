from django.db import transaction
from rest_framework.exceptions import ValidationError
from .models import CourseRegistration
class RegistrationService:
    @staticmethod
    @transaction.atomic
    def register(student, offering):
        if student.semester != offering.course.semester: raise ValidationError("Course is not eligible for this semester.")
        if CourseRegistration.objects.filter(offering=offering, status="registered").count() >= offering.capacity: raise ValidationError("Course capacity has been reached.")
        prerequisites = offering.course.prerequisites.all()
        completed = student.registrations.filter(status="registered", offering__course__in=prerequisites).values_list("offering__course_id", flat=True)
        if prerequisites.exclude(id__in=completed).exists(): raise ValidationError("Prerequisite requirements have not been met.")
        registration, created = CourseRegistration.objects.get_or_create(student=student, offering=offering, defaults={"status": "registered"})
        if not created and registration.status == "registered": raise ValidationError("Already registered for this course.")
        if not created: registration.status = "registered"; registration.save(update_fields=["status", "updated_at"])
        return registration

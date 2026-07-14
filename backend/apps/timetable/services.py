from rest_framework.exceptions import ValidationError
from .models import TimetableSlot
class TimetableService:
    @staticmethod
    def validate(slot):
        overlapping = TimetableSlot.objects.filter(day_of_week=slot.day_of_week, start_time__lt=slot.end_time, end_time__gt=slot.start_time).exclude(pk=slot.pk)
        if overlapping.filter(classroom=slot.classroom).exists(): raise ValidationError("Classroom clash detected.")
        if overlapping.filter(offering__faculty=slot.offering.faculty).exists(): raise ValidationError("Faculty clash detected.")
        student_ids = slot.offering.registrations.filter(status="registered").values("student_id")
        if overlapping.filter(offering__registrations__student_id__in=student_ids, offering__registrations__status="registered").exists(): raise ValidationError("Student clash detected.")

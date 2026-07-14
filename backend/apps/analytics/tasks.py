from datetime import date
from celery import shared_task
from django.db.models import Count, Q, Sum
from .models import AnalyticsSnapshot
@shared_task
def run_all_analytics():
    from apps.attendance.models import AttendanceRecord
    from apps.fees.models import Payment
    total=AttendanceRecord.objects.count(); present=AttendanceRecord.objects.filter(status__in=["present", "late", "excused"]).count()
    AnalyticsSnapshot.objects.update_or_create(key="attendance", scope="university", period=date.today(), defaults={"data": {"total": total, "present": present, "percentage": round(present * 100 / total, 2) if total else 0}})
    collected=Payment.objects.aggregate(total=Sum("amount"))["total"] or 0
    AnalyticsSnapshot.objects.update_or_create(key="fees", scope="university", period=date.today(), defaults={"data": {"collection": str(collected)}})
    return "analytics snapshots generated"

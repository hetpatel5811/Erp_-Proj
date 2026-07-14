from django.db.models import Count, Q
from rest_framework import serializers
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from .models import AttendanceSession, AttendanceRecord
class SessionSerializer(serializers.ModelSerializer):
    class Meta: model = AttendanceSession; fields = "__all__"
class RecordSerializer(serializers.ModelSerializer):
    class Meta: model = AttendanceRecord; fields = "__all__"
class AttendanceSessionViewSet(ModelViewSet):
    queryset = AttendanceSession.objects.select_related("offering"); serializer_class = SessionSerializer; filterset_fields = ["offering", "held_on"]
class AttendanceRecordViewSet(ModelViewSet):
    queryset = AttendanceRecord.objects.select_related("session", "student"); serializer_class = RecordSerializer; filterset_fields = ["session", "student", "status"]
    @action(detail=False, methods=["get"])
    def summary(self, request):
        qs = self.filter_queryset(self.get_queryset()).values("student_id").annotate(total=Count("id"), present=Count("id", filter=Q(status__in=["present", "late", "excused"])))
        return Response([{**row, "percentage": round(100 * row["present"] / row["total"], 2) if row["total"] else 0} for row in qs])

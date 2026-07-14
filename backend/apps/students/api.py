import csv
from django.http import HttpResponse
from rest_framework import serializers
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from .models import Student
class StudentSerializer(serializers.ModelSerializer):
    class Meta: model = Student; fields = "__all__"
class StudentViewSet(ModelViewSet):
    queryset = Student.objects.select_related("user", "department"); serializer_class = StudentSerializer; filterset_fields = ["department", "semester", "status", "gender"]; search_fields = ["roll_number", "enrollment_number", "user__first_name", "user__last_name", "user__email"]
    @action(detail=False, methods=["get"])
    def export(self, request):
        response = HttpResponse(content_type="text/csv"); response["Content-Disposition"] = 'attachment; filename="students.csv"'; writer = csv.writer(response); writer.writerow(["roll_number", "enrollment_number", "name", "department", "semester", "status"])
        for s in self.filter_queryset(self.get_queryset()): writer.writerow([s.roll_number, s.enrollment_number, s.user.get_full_name(), s.department.code, s.semester, s.status])
        return response

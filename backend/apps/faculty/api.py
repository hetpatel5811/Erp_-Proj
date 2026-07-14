from rest_framework import serializers
from rest_framework.viewsets import ModelViewSet
from .models import Faculty
class FacultySerializer(serializers.ModelSerializer):
    class Meta: model = Faculty; fields = "__all__"
class FacultyViewSet(ModelViewSet):
    queryset = Faculty.objects.select_related("user", "department"); serializer_class = FacultySerializer; filterset_fields = ["department", "designation"]; search_fields = ["employee_id", "user__first_name", "user__last_name"]

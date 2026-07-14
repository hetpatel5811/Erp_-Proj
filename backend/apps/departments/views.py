from rest_framework.viewsets import ModelViewSet
from .models import Department
from .serializers import DepartmentSerializer
class DepartmentViewSet(ModelViewSet):
    queryset = Department.objects.select_related("hod").all(); serializer_class = DepartmentSerializer; search_fields = ["code", "name"]; ordering_fields = ["code", "name", "created_at"]

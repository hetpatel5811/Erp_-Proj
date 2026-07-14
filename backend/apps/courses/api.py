from rest_framework import serializers
from rest_framework.viewsets import ModelViewSet
from .models import Course, CourseOffering
class CourseSerializer(serializers.ModelSerializer):
    class Meta: model = Course; fields = "__all__"
class CourseOfferingSerializer(serializers.ModelSerializer):
    class Meta: model = CourseOffering; fields = "__all__"
class CourseViewSet(ModelViewSet):
    queryset = Course.objects.select_related("department").prefetch_related("prerequisites"); serializer_class = CourseSerializer; filterset_fields = ["department", "semester"]; search_fields = ["code", "name"]
class OfferingViewSet(ModelViewSet):
    queryset = CourseOffering.objects.select_related("course", "faculty"); serializer_class = CourseOfferingSerializer; filterset_fields = ["course", "faculty", "academic_year", "term"]

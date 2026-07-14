from rest_framework import serializers
from rest_framework.viewsets import ModelViewSet
from .models import GradingScheme, ExamResult
from .services import GradingService
class SchemeSerializer(serializers.ModelSerializer):
    class Meta: model=GradingScheme; fields="__all__"
class ResultSerializer(serializers.ModelSerializer):
    class Meta: model=ExamResult; fields="__all__"
    def create(self, validated_data):
        scheme = GradingScheme.objects.first()
        if scheme: validated_data["grade"], validated_data["grade_points"] = GradingService.calculate(validated_data["marks"], scheme.bands)
        return super().create(validated_data)
class SchemeViewSet(ModelViewSet): queryset=GradingScheme.objects.all(); serializer_class=SchemeSerializer
class ResultViewSet(ModelViewSet): queryset=ExamResult.objects.select_related("exam", "student"); serializer_class=ResultSerializer; filterset_fields=["exam", "student", "grade"]

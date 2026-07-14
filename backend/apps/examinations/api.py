from rest_framework import serializers
from rest_framework.viewsets import ModelViewSet
from .models import Exam
class ExamSerializer(serializers.ModelSerializer):
    class Meta: model = Exam; fields = "__all__"
    def validate(self, attrs):
        if attrs["ends_at"] <= attrs["starts_at"]: raise serializers.ValidationError("Exam end must be after start.")
        return attrs
class ExamViewSet(ModelViewSet): queryset=Exam.objects.select_related("offering", "classroom").prefetch_related("invigilators"); serializer_class=ExamSerializer; filterset_fields=["offering"]

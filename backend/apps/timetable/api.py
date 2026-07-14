from rest_framework import serializers
from rest_framework.viewsets import ModelViewSet
from .models import Classroom, TimetableSlot
from .services import TimetableService
class ClassroomSerializer(serializers.ModelSerializer):
    class Meta: model = Classroom; fields = "__all__"
class SlotSerializer(serializers.ModelSerializer):
    class Meta: model = TimetableSlot; fields = "__all__"
    def validate(self, attrs):
        instance = TimetableSlot(**attrs); TimetableService.validate(instance); return attrs
class ClassroomViewSet(ModelViewSet): queryset = Classroom.objects.all(); serializer_class = ClassroomSerializer
class SlotViewSet(ModelViewSet): queryset = TimetableSlot.objects.select_related("offering", "classroom"); serializer_class = SlotSerializer; filterset_fields = ["offering", "classroom", "day_of_week"]

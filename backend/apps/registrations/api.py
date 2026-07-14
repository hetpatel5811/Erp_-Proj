from rest_framework import serializers
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from .models import CourseRegistration
from .services import RegistrationService
class RegistrationSerializer(serializers.ModelSerializer):
    class Meta: model = CourseRegistration; fields = "__all__"; read_only_fields = ["student"]
class RegistrationViewSet(ModelViewSet):
    queryset = CourseRegistration.objects.select_related("student", "offering__course"); serializer_class = RegistrationSerializer; filterset_fields = ["student", "offering", "status"]
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data); serializer.is_valid(raise_exception=True)
        registration = RegistrationService.register(request.user.student_profile, serializer.validated_data["offering"])
        return Response(self.get_serializer(registration).data, status=201)
    @action(detail=True, methods=["post"])
    def drop(self, request, pk=None):
        registration = self.get_object(); registration.status = "dropped"; registration.save(update_fields=["status", "updated_at"]); return Response(RegistrationSerializer(registration).data)

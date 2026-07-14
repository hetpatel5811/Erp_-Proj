from rest_framework import serializers
from rest_framework.viewsets import ReadOnlyModelViewSet
from .models import AuditEvent
class AuditSerializer(serializers.ModelSerializer):
    class Meta: model=AuditEvent; fields="__all__"
class AuditViewSet(ReadOnlyModelViewSet): queryset=AuditEvent.objects.select_related("actor"); serializer_class=AuditSerializer; filterset_fields=["actor", "action", "resource"]

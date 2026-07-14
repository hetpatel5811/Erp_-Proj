from django.utils import timezone
from rest_framework import serializers
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ReadOnlyModelViewSet
from .models import Notification
class NotificationSerializer(serializers.ModelSerializer):
    class Meta: model=Notification; fields="__all__"
class NotificationViewSet(ReadOnlyModelViewSet):
    serializer_class=NotificationSerializer
    def get_queryset(self): return Notification.objects.filter(recipient=self.request.user)
    @action(detail=True, methods=["post"])
    def read(self, request, pk=None):
        n=self.get_object(); n.read_at=timezone.now(); n.save(update_fields=["read_at", "updated_at"]); return Response(NotificationSerializer(n).data)

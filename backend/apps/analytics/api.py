from rest_framework import serializers
from rest_framework.viewsets import ReadOnlyModelViewSet
from .models import AnalyticsSnapshot
class SnapshotSerializer(serializers.ModelSerializer):
    class Meta: model=AnalyticsSnapshot; fields="__all__"
class AnalyticsViewSet(ReadOnlyModelViewSet): queryset=AnalyticsSnapshot.objects.all(); serializer_class=SnapshotSerializer; filterset_fields=["key", "scope", "period"]

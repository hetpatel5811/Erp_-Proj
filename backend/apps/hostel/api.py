from rest_framework import serializers
from rest_framework.viewsets import ModelViewSet
from .models import HostelBuilding, HostelRoom, Bed, HostelAllocation
class BuildingSerializer(serializers.ModelSerializer):
    class Meta: model=HostelBuilding; fields="__all__"
class RoomSerializer(serializers.ModelSerializer):
    class Meta: model=HostelRoom; fields="__all__"
class BedSerializer(serializers.ModelSerializer):
    class Meta: model=Bed; fields="__all__"
class AllocationSerializer(serializers.ModelSerializer):
    class Meta: model=HostelAllocation; fields="__all__"
class BuildingViewSet(ModelViewSet): queryset=HostelBuilding.objects.all(); serializer_class=BuildingSerializer
class RoomViewSet(ModelViewSet): queryset=HostelRoom.objects.select_related("building"); serializer_class=RoomSerializer
class BedViewSet(ModelViewSet): queryset=Bed.objects.select_related("room"); serializer_class=BedSerializer
class AllocationViewSet(ModelViewSet): queryset=HostelAllocation.objects.select_related("student", "bed"); serializer_class=AllocationSerializer; filterset_fields=["student", "bed"]

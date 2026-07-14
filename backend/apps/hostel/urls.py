from rest_framework.routers import DefaultRouter
from .api import BuildingViewSet, RoomViewSet, BedViewSet, AllocationViewSet
router=DefaultRouter(); router.register("hostel-buildings", BuildingViewSet); router.register("hostel-rooms", RoomViewSet); router.register("hostel-beds", BedViewSet); router.register("hostel-allocations", AllocationViewSet); urlpatterns=router.urls

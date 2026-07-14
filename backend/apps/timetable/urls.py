from rest_framework.routers import DefaultRouter
from .api import ClassroomViewSet, SlotViewSet
router=DefaultRouter(); router.register("classrooms", ClassroomViewSet); router.register("timetable-slots", SlotViewSet); urlpatterns=router.urls

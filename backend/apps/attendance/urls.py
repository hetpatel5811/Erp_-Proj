from rest_framework.routers import DefaultRouter
from .api import AttendanceSessionViewSet, AttendanceRecordViewSet
router = DefaultRouter(); router.register("attendance-sessions", AttendanceSessionViewSet); router.register("attendance-records", AttendanceRecordViewSet); urlpatterns = router.urls

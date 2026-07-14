from rest_framework.routers import DefaultRouter
from .api import FacultyViewSet
router = DefaultRouter(); router.register("faculty", FacultyViewSet); urlpatterns = router.urls

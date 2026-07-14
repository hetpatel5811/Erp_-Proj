from rest_framework.routers import DefaultRouter
from .api import StudentViewSet
router = DefaultRouter(); router.register("students", StudentViewSet); urlpatterns = router.urls

from rest_framework.routers import DefaultRouter
from .api import CourseViewSet, OfferingViewSet
router = DefaultRouter(); router.register("courses", CourseViewSet); router.register("course-offerings", OfferingViewSet); urlpatterns = router.urls

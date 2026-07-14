from rest_framework.routers import DefaultRouter
from .api import AnalyticsViewSet
router=DefaultRouter(); router.register("analytics", AnalyticsViewSet); urlpatterns=router.urls

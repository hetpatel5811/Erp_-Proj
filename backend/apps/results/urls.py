from rest_framework.routers import DefaultRouter
from .api import SchemeViewSet, ResultViewSet
router=DefaultRouter(); router.register("grading-schemes", SchemeViewSet); router.register("results", ResultViewSet); urlpatterns=router.urls

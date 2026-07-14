from rest_framework.routers import DefaultRouter
from .api import RegistrationViewSet
router = DefaultRouter(); router.register("registrations", RegistrationViewSet); urlpatterns = router.urls

from rest_framework.routers import DefaultRouter
from .api import ExamViewSet
router=DefaultRouter(); router.register("exams", ExamViewSet); urlpatterns=router.urls

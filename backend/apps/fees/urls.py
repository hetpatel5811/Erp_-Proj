from rest_framework.routers import DefaultRouter
from .api import FeeStructureViewSet, InvoiceViewSet, PaymentViewSet
router=DefaultRouter(); router.register("fee-structures", FeeStructureViewSet); router.register("invoices", InvoiceViewSet); router.register("payments", PaymentViewSet); urlpatterns=router.urls

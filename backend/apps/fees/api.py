from rest_framework import serializers
from rest_framework.viewsets import ModelViewSet
from .models import FeeStructure, Invoice, Payment
from .services import PaymentService
class FeeStructureSerializer(serializers.ModelSerializer):
    class Meta: model=FeeStructure; fields="__all__"
class InvoiceSerializer(serializers.ModelSerializer):
    class Meta: model=Invoice; fields="__all__"
class PaymentSerializer(serializers.ModelSerializer):
    class Meta: model=Payment; fields="__all__"
    def create(self, validated_data): return PaymentService.record(**validated_data)
class FeeStructureViewSet(ModelViewSet): queryset=FeeStructure.objects.all(); serializer_class=FeeStructureSerializer
class InvoiceViewSet(ModelViewSet): queryset=Invoice.objects.select_related("student", "structure"); serializer_class=InvoiceSerializer; filterset_fields=["student", "status"]
class PaymentViewSet(ModelViewSet): queryset=Payment.objects.select_related("invoice"); serializer_class=PaymentSerializer; filterset_fields=["invoice", "method"]

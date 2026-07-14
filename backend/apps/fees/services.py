from django.db import transaction
from rest_framework.exceptions import ValidationError
from .models import Payment, Invoice
class PaymentService:
    @staticmethod
    @transaction.atomic
    def record(invoice, amount, paid_at, reference, method):
        if amount <= 0: raise ValidationError("Payment amount must be positive.")
        paid = sum(invoice.payments.values_list("amount", flat=True))
        if paid + amount > invoice.amount: raise ValidationError("Payment exceeds invoice balance.")
        payment=Payment.objects.create(invoice=invoice, amount=amount, paid_at=paid_at, reference=reference, method=method)
        invoice.status = "paid" if paid + amount == invoice.amount else "partial"; invoice.save(update_fields=["status", "updated_at"]); return payment

from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from .models import Notification

@shared_task(autoretry_for=(Exception,), retry_backoff=True, max_retries=3)
def send_notification_email(notification_id: str):
    notification = Notification.objects.select_related("recipient").get(pk=notification_id)
    if notification.recipient.email:
        send_mail(notification.title, notification.body, settings.DEFAULT_FROM_EMAIL, [notification.recipient.email], fail_silently=False)

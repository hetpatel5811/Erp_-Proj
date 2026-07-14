from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from django.core.mail import send_mail
from django.db import transaction
from .models import Notification

class NotificationService:
    @staticmethod
    @transaction.atomic
    def notify(recipient, notification_type, title, body, payload=None, send_email=False):
        notification = Notification.objects.create(recipient=recipient, type=notification_type, title=title, body=body, payload=payload or {})
        transaction.on_commit(lambda: NotificationService.publish(notification))
        if send_email and recipient.email:
            from .tasks import send_notification_email
            transaction.on_commit(lambda: send_notification_email.delay(str(notification.id)))
        return notification

    @staticmethod
    def publish(notification):
        async_to_sync(get_channel_layer().group_send)(f"notifications_{notification.recipient_id}", {"type": "notification", "data": {"id": str(notification.id), "type": notification.type, "title": notification.title, "body": notification.body, "payload": notification.payload, "created_at": notification.created_at}})

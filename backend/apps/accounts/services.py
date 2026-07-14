from django.contrib.auth import authenticate
from django.utils import timezone
from rest_framework.exceptions import AuthenticationFailed
from .models import LoginEvent

class AuthenticationService:
    @staticmethod
    def authenticate(email, password, request):
        user = authenticate(request, username=email, password=password)
        event = LoginEvent.objects.create(user=user, email=email, ip_address=request.META.get("REMOTE_ADDR"), user_agent=request.META.get("HTTP_USER_AGENT", ""), successful=bool(user))
        if not user: raise AuthenticationFailed("Invalid credentials.")
        if user.locked_until and user.locked_until > timezone.now(): raise AuthenticationFailed("Account is temporarily locked.")
        return user

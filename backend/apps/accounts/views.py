from django_ratelimit.decorators import ratelimit
from rest_framework import permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import LoginSerializer, UserSerializer, ChangePasswordSerializer
from .services import AuthenticationService

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
@ratelimit(key="ip", rate="10/m", block=True)
def login(request):
    s = LoginSerializer(data=request.data); s.is_valid(raise_exception=True)
    user = AuthenticationService.authenticate(**s.validated_data, request=request)
    refresh = RefreshToken.for_user(user)
    return Response({"access": str(refresh.access_token), "refresh": str(refresh), "user": UserSerializer(user).data})
@api_view(["GET"])
def profile(request): return Response(UserSerializer(request.user).data)
@api_view(["POST"])
def change_password(request):
    s = ChangePasswordSerializer(data=request.data, context={"request": request}); s.is_valid(raise_exception=True)
    if not request.user.check_password(s.validated_data["old_password"]): return Response({"detail": "Current password is incorrect."}, status=400)
    request.user.set_password(s.validated_data["new_password"]); request.user.save(update_fields=["password"]); return Response(status=status.HTTP_204_NO_CONTENT)

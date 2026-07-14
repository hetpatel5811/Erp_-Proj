from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView, TokenBlacklistView
from . import views
urlpatterns = [path("login/", views.login), path("refresh/", TokenRefreshView.as_view()), path("logout/", TokenBlacklistView.as_view()), path("profile/", views.profile), path("change-password/", views.change_password)]

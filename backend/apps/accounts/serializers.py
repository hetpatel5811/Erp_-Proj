from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import User
class UserSerializer(serializers.ModelSerializer):
    roles = serializers.SerializerMethodField()
    class Meta: model = User; fields = ["id", "email", "username", "first_name", "last_name", "phone", "is_email_verified", "roles"]
    def get_roles(self, obj): return list(obj.role_assignments.values_list("role__code", flat=True))
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField(); password = serializers.CharField(write_only=True)
class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True); new_password = serializers.CharField(write_only=True)
    def validate_new_password(self, value): validate_password(value, self.context["request"].user); return value

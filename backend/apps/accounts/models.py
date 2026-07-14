from django.contrib.auth.models import AbstractUser
from django.db import models
from apps.core.models import TimeStampedUUIDModel

class User(AbstractUser, TimeStampedUUIDModel):
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=150, unique=True)
    phone = models.CharField(max_length=32, blank=True)
    is_email_verified = models.BooleanField(default=False)
    locked_until = models.DateTimeField(null=True, blank=True)
    failed_login_count = models.PositiveSmallIntegerField(default=0)
    mfa_enabled = models.BooleanField(default=False)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

class Role(TimeStampedUUIDModel):
    class Code(models.TextChoices):
        SUPER_ADMIN = "super_admin", "Super Admin"; UNIVERSITY_ADMIN = "university_admin", "University Admin"; DEPARTMENT_HEAD = "department_head", "Department Head"; FACULTY = "faculty", "Faculty"; STAFF = "staff", "Staff"; STUDENT = "student", "Student"
    code = models.CharField(max_length=32, choices=Code.choices, unique=True)
    name = models.CharField(max_length=100)

class Permission(TimeStampedUUIDModel):
    resource = models.CharField(max_length=64)
    action = models.CharField(max_length=32)
    class Meta: constraints = [models.UniqueConstraint(fields=["resource", "action"], name="uq_permission_resource_action")]

class RolePermission(TimeStampedUUIDModel):
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="role_permissions")
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
    class Meta: constraints = [models.UniqueConstraint(fields=["role", "permission"], name="uq_role_permission")]

class UserRole(TimeStampedUUIDModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="role_assignments")
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="user_assignments")
    department = models.ForeignKey("departments.Department", null=True, blank=True, on_delete=models.CASCADE)
    class Meta: constraints = [models.UniqueConstraint(fields=["user", "role", "department"], name="uq_user_role_scope")]

class LoginEvent(TimeStampedUUIDModel):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name="login_events")
    email = models.EmailField()
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    successful = models.BooleanField(default=False)
    device_fingerprint = models.CharField(max_length=256, blank=True)

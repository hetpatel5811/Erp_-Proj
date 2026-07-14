from rest_framework.permissions import BasePermission
from .models import RolePermission

class HasERPAccess(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated: return False
        if request.user.is_superuser or request.user.role_assignments.filter(role__code="super_admin").exists(): return True
        required = getattr(view, "required_permission", None)
        if not required: return True
        resource, action = required
        return RolePermission.objects.filter(role__user_assignments__user=request.user, permission__resource=resource, permission__action=action).exists()
    def has_object_permission(self, request, view, obj):
        if request.user.is_superuser: return True
        if hasattr(obj, "user_id") and obj.user_id == request.user.id: return True
        if hasattr(obj, "student") and getattr(obj.student, "user_id", None) == request.user.id: return True
        return self.has_permission(request, view)

from rest_framework.permissions import BasePermission
from rest_framework.exceptions import NotAuthenticated
from .models import UserRole
from .rbac_utils import user_has_permission


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        return UserRole.objects.filter(
            user=user,
            role__name='admin'
        ).exists()


class HasResourcePermission(BasePermission):
    def __init__(self, resource: str, permission: str):
        self.resource_name = resource
        self.permission_name = permission

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            raise NotAuthenticated("Требуется аутентификация (JWT токен).")

        return user_has_permission(user, self.resource_name, self.permission_name)


def RequirePermission(resource: str, permission: str):
    class _WrappedPermission(HasResourcePermission):
        def __init__(self):
            super().__init__(resource, permission)

    return _WrappedPermission

from .models import RolePermission, UserRole


def user_has_permission(user, resource_name: str, permission_name: str) -> bool:
    if not user.is_authenticated:
        return False

    user_roles = UserRole.objects.filter(user=user).values_list("role_id", flat=True)

    if not user_roles:
        return False

    return RolePermission.objects.filter(
        role_id__in=user_roles,
        resource__name=resource_name,
        permission__name=permission_name,
    ).exists()

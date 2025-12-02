from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsAdmin
from accounts.serializers_rbac import (
    RoleSerializer,
    ResourceSerializer,
    PermissionSerializer,
    RolePermissionSerializer,
    AssignRoleSerializer,
    AddRolePermissionSerializer
)
from accounts.models import Role, Resource, Permission, RolePermission, UserRole, User


class RolesListView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request):
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data)


class ResourcesListView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request):
        resources = Resource.objects.all()
        serializer = ResourceSerializer(resources, many=True)
        return Response(serializer.data)


class PermissionsListView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request):
        permissions = Permission.objects.all()
        serializer = PermissionSerializer(permissions, many=True)
        return Response(serializer.data)


class RolePermissionsView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request, role_id):
        role_perms = RolePermission.objects.filter(role_id=role_id)
        serializer = RolePermissionSerializer(role_perms, many=True)
        return Response(serializer.data)


class AssignRoleView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def post(self, request):
        serializer = AssignRoleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = User.objects.get(id=serializer.validated_data["user_id"])
        role = Role.objects.get(id=serializer.validated_data["role_id"])

        UserRole.objects.get_or_create(user=user, role=role)

        return Response(
            {"message": "Роль назначена пользователю"},
            status=status.HTTP_200_OK
        )


class AddRolePermissionView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def post(self, request):
        serializer = AddRolePermissionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        role = Role.objects.get(id=serializer.validated_data["role_id"])
        res = Resource.objects.get(id=serializer.validated_data["resource_id"])
        perm = Permission.objects.get(id=serializer.validated_data["permission_id"])

        RolePermission.objects.get_or_create(
            role=role,
            resource=res,
            permission=perm
        )

        return Response(
            {"message": "Право добавлено роли"},
            status=status.HTTP_200_OK
        )

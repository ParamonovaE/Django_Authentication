from rest_framework import serializers
from .models import Role, Resource, Permission, RolePermission


class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ['id', 'name']


class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = ['id', 'name']


class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ['id', 'name']


class RolePermissionSerializer(serializers.ModelSerializer):
    role = RoleSerializer()
    resource = ResourceSerializer()
    permission = PermissionSerializer()

    class Meta:
        model = RolePermission
        fields = ['id', 'role', 'resource', 'permission']


class AssignRoleSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()
    role_id = serializers.IntegerField()


class AddRolePermissionSerializer(serializers.Serializer):
    role_id = serializers.IntegerField()
    resource_id = serializers.IntegerField()
    permission_id = serializers.IntegerField()

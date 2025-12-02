"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from accounts.mock_views import ProductsListView, ProductsCreateView
from accounts.views_rbac import RolesListView, ResourcesListView, PermissionsListView, RolePermissionsView, AssignRoleView, AddRolePermissionView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/rbac/roles/', RolesListView.as_view(), name='rbac-roles'),
    path('api/rbac/resources/', ResourcesListView.as_view(), name='rbac-resources'),
    path('api/rbac/permissions/', PermissionsListView.as_view(), name='rbac-permissions'),
    path('api/rbac/roles/<int:role_id>/permissions/', RolePermissionsView.as_view(), name='rbac-role-permissions'),
    path('api/rbac/assign-role/', AssignRoleView.as_view(), name='rbac-assign-role'),
    path('api/rbac/add-role-permission/', AddRolePermissionView.as_view(), name='rbac-add-role-permission'),
    path("api/mock/products/", ProductsListView.as_view()),
    path("api/mock/products/create/", ProductsCreateView.as_view()),
]

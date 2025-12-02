from django.core.management.base import BaseCommand
from accounts.models import Role, Resource, Permission, RolePermission, UserRole, User


class Command(BaseCommand):
    help = "Создаёт роли, ресурсы и разрешения для системы RBAC"

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS("Создание начальных данных RBAC"))

        # Роли
        admin_role, _ = Role.objects.get_or_create(name="admin")
        user_role, _ = Role.objects.get_or_create(name="user")

        # Ресурсы
        products_res, _ = Resource.objects.get_or_create(name="products")
        orders_res, _ = Resource.objects.get_or_create(name="orders")

        # Разрешения
        read_perm, _ = Permission.objects.get_or_create(name="read")
        write_perm, _ = Permission.objects.get_or_create(name="write")
        update_perm, _ = Permission.objects.get_or_create(name="update")
        delete_perm, _ = Permission.objects.get_or_create(name="delete")

        # Назначаем все разрешения роли admin
        all_resources = [products_res, orders_res]
        all_permissions = [read_perm, write_perm, update_perm, delete_perm]

        for res in all_resources:
            for perm in all_permissions:
                RolePermission.objects.get_or_create(
                    role=admin_role,
                    resource=res,
                    permission=perm,
                )

        # Назначаем обычному пользователю только read
        RolePermission.objects.get_or_create(role=user_role, resource=products_res, permission=read_perm)
        RolePermission.objects.get_or_create(role=user_role, resource=orders_res, permission=read_perm)

        # Создаём тестового пользователя
        admin_email = "admin@example.com"
        if not User.objects.filter(email=admin_email).exists():
            admin = User.objects.create_superuser(
                email=admin_email,
                password="admin123",
                first_name="Админ",
                last_name="Администраторов",
                middle_name="Админович",
            )
            UserRole.objects.create(user=admin, role=admin_role)
            self.stdout.write(self.style.SUCCESS("Создан суперпользователь admin@example.com / admin123"))

        # Создаём обычного пользователя 
        user_email = "user@example.com"
        if not User.objects.filter(email=user_email).exists():
            user = User.objects.create_user(
                email=user_email,
                password="user123",
                first_name="Павел",
                last_name="Пользователь",
                middle_name="Тестович",
            )
            UserRole.objects.create(user=user, role=user_role)
            self.stdout.write(self.style.SUCCESS("Создан пользователь user@example.com / user123"))

        self.stdout.write(self.style.SUCCESS("RBAC успешно заполнено!"))

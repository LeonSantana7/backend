# src/core/management/commands/seed_roles.py
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from core.models import Order

class Command(BaseCommand):
    help = 'Cria roles (grupos) padrão e atribui permissões de Order.'

    def handle(self, *args, **options):
        self.stdout.write("Iniciando o seed de roles e permissões...")

        # 1. Pega o ContentType do modelo Order
        try:
            content_type = ContentType.objects.get_for_model(Order)
        except ContentType.DoesNotExist:
            self.stdout.write(self.style.ERROR('Modelo Order não encontrado. Rode as migrações primeiro.'))
            return

        # 2. Define as permissões para cada role
        order_permissions = {
            'order_viewer': ['order_list', 'order_detail'],
            'order_editor': ['order_list', 'order_detail', 'order_create', 'order_update'],
            'order_admin': ['order_list', 'order_detail', 'order_create', 'order_update', 'order_delete'],
        }

        # 3. Itera e cria os grupos e atribui as permissões
        for group_name, perm_codenames in order_permissions.items():
            group, created = Group.objects.get_or_create(name=group_name)
            
            permissions = Permission.objects.filter(
                content_type=content_type,
                codename__in=perm_codenames
            )
            
            group.permissions.set(permissions)
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Grupo "{group_name}" criado e permissões atribuídas.'))
            else:
                self.stdout.write(self.style.WARNING(f'Grupo "{group_name}" já existia. Permissões atualizadas.'))

        self.stdout.write(self.style.SUCCESS('Seed de roles concluído com sucesso!'))
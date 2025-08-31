from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Role

class CustomUserAdmin(UserAdmin):
    """
    Define a visualização customizada para o nosso modelo de usuário no admin.
    """
    model = CustomUser
    # Adiciona o campo 'role' aos formulários de criação e edição do usuário no admin.
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('role',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('role',)}),
    )
    list_display = ['username', 'email', 'role', 'is_staff'] # Mostra o cargo na lista de usuários


# Registra os modelos no site de administração.
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Role)
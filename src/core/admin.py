from django.contrib import admin
from core.models.user import OrderPermission

@admin.register(OrderPermission)
class OrderPermissionAdmin(admin.ModelAdmin):
    list_display = ["user", "can_list", "can_detail", "can_create", "can_update", "can_delete"]
    list_editable = ["can_list", "can_detail", "can_create", "can_update", "can_delete"]
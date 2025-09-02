from django.db import models
from django.contrib.auth.models import User

class OrderPermission(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="order_permissions")
    can_list = models.BooleanField(default=False)
    can_detail = models.BooleanField(default=False)
    can_create = models.BooleanField(default=False)
    can_update = models.BooleanField(default=False)
    can_delete = models.BooleanField(default=False)

    def __str__(self):
        return f"Permissões de {self.user.username}"